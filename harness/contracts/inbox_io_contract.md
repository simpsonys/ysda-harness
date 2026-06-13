---
type: harness_contract
name: inbox_io_contract
status: stable
---

# Work Inbox Input/Output 처리 계약서 (inbox_io_contract.md)

사용자가 입력한 raw work memo(`<inbox>/latest_md.md`)를 AI 에이전트가 처리할 때 따르는 입출력 규약과 라우팅 규칙입니다. `<inbox>/`는 처리 대기열이며, 정리 결과는 적절한 work 도메인 노트로 라우팅됩니다.

> **도메인 추상화**: 도메인은 키(`projects`, `meetings`, `decisions`, `actions`, `risks`, `people`, `references`, `daily`, `weekly`, `work_boundary`)로 참조하고, 실제 폴더는 `vault_config.local.yaml`의 `domains` 매핑에서 해석합니다. 아래 `40_Meetings` 등은 기본 레이아웃 예시입니다.

---

## 1. 입력 규칙 (Input)
- **입력 소스**: `<inbox>/latest_md.md`에 적은 회의 메모, 업무 맥락, 떠오른 액션, 결정/리스크, 사람 관련 메모 등.
- **허용 타입**: markdown, plain text, 붙여넣은 표/목록, 회의 요약. (음성/녹취/대용량 첨부는 권장하지 않음 — 기밀 위험)
- **Inbox queue rule**: `<inbox>/`는 미처리 입력만 둔다. `<inbox>/tmp/**/*.md`는 scratch로 분석/정리 대상에서 제외.

## 2. Confidentiality 우선 처리 (Confidentiality-first)
입력을 분석하기 전에 **민감도부터 판정**한다 (자세한 내용은 `docs/confidentiality-policy.md`).
- 모든 산출 노트 frontmatter에 `confidentiality` 필드를 채운다: `public_sample | personal_work | internal | sensitive | restricted` (미지정 시 config의 `default_confidentiality` = `internal`).
- 민감 여부가 모호하면 `review: required`로 표시하고 보수적으로 상위 레벨(`sensitive`)을 적용한다.
- **`restricted` 입력은 원문(raw)을 verbatim으로 보존/아카이브하지 않는다.** 요약·결정·액션 등 운영에 필요한 최소 구조만 남기고, 원문은 공식 시스템(Jira/Confluence/사내 보안 스토리지)에 둔다.
- 다음은 가능한 한 저장하지 않는다: 실고객 데이터, 임직원 개인정보, 미공개 제품 상세, 자격증명/토큰, 민감 맥락의 내부 URL, 기밀 지표, 법무/컴플라이언스 민감 자료, 사내 기밀 문서 원문(로컬 전용 의도가 명확한 경우 제외).

## 3. 라우팅 규칙 (Routing)
| 분류 | 도메인 키 | 라우팅 대상 | 규칙 |
| :--- | :--- | :--- | :--- |
| 오늘 업무 맥락 | `daily` | `daily/YYYY-MM-DD.md` | 무슨 일이 있었는지, 무엇이 바뀌었는지, 후속 필요, 업무량/경계 신호 |
| 주간 상태 | `weekly` | `weekly/YYYY-Www.md` | 프로젝트 상태, 결정, 리스크, 지연 액션, 에스컬레이션 후보, 다음 주 포커스 |
| 프로젝트 | `projects` | `projects/<프로젝트>.md` | overview/goals/scope/stakeholders/milestones/open issues/status |
| 회의 | `meetings` | `meetings/YYYY-MM-DD_<주제>.md` | 목적/참석/논의/결정/액션/팔로업 owner·date |
| 결정 | `decisions` | `decisions/<번호>_<제목>.md` | ADR형. 덮어쓰지 않고 새 번호로 추가 |
| 액션 | `actions` | `actions/` 또는 `_dashboard/action_board.md` | task/owner/due/status/source/next step |
| 리스크 | `risks` | `risks/<제목>.md` 또는 `_dashboard/risk_board.md` | cause/impact/probability/severity/mitigation/escalation |
| 사람/이해관계자 | `people` | `people/<역할-별칭>.md` | 기본 `confidentiality: sensitive`, 실명 대신 역할/이니셜/별칭 사용 |
| 참조 | `references` | `references/<제목>.md` | 외부/내부 참조 요약 + 링크. 기밀 URL 본문 저장 금지 |
| 업무 경계 | `work_boundary` | `work_boundary/<제목>.md` (없으면 `daily`/`weekly`에 신호 기록) | 과부하/반복 인터럽트/책임 모호/무리한 기대/건강 리스크/경계 액션 |

## 4. 액션/결정/리스크 세부
- **작은 액션**: 개별 파일 대신 `_dashboard/action_board.md`에 `- [ ] [YYYY-MM-DD] 내용 (@project) (owner) (due)` 누적.
- **큰 액션**: `templates/action_item.md`로 개별 파일 생성 후 보드에 링크.
- **결정**: `templates/decision_record.md`로 ADR 생성, 기존 결정 덮어쓰기 금지(새 번호). `revisit_trigger` 기입.
- **리스크**: 경미하면 `risk_board.md` 한 줄, 치명적이면 `templates/risk_note.md`로 분리 후 보드 링크. 에스컬레이션 조건 명시.

## 5. 추적성 (Traceability, 기밀 인지형)
- 결론은 `Dashboard → Project/Status → Daily/Weekly → (필요 시) 회의/결정/리스크 노트`로 역추적 가능해야 한다.
- 단, 공식 시스템(Jira/Confluence/메일)이 원천인 경우 **원문 복제 대신 링크/식별자**(이슈 키 등)로 참조한다. 출처 불명 시 `(source 확인 필요)` 기입.

## 6. 파일 안전 규칙
- `<inbox>/latest_md.md`는 라우팅이 완료·검증된 후에만 비운다.
- `restricted`/`sensitive` 원문을 inbox에 방치하지 않는다.
- 사용자 동의 없이 원본 메모를 무단 삭제하지 않는다.

## 7. 언어 및 문서 동기화
- 사용자 대면 텍스트는 기본 **한국어** (기술 용어/식별자는 영어 유지).
- 도메인/구조/스키마 변경 시 README, AGENTS, `harness/config`, templates, schemas, examples, tests를 동일 작업 내에서 동기화한다.
