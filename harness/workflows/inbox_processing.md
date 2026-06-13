---
type: harness_workflow
name: inbox_processing
status: stable
---

# Workflow: Inbox Processing

사용자가 **"inbox 정리해줘"**라고 지시했을 때 실행되는 핵심 워크플로우입니다.

## 트리거 (Triggers)
| 사용자 명령어 | 실행 워크플로우 | 참조 |
| :--- | :--- | :--- |
| "inbox 정리해줘" | 17-step inbox pipeline | `prompts/process_inbox.md`, `contracts/inbox_io_contract.md` |
| "이 이미지 정리해줘" | 비텍스트 아티팩트 처리 (Contract §E) | `contracts/inbox_io_contract.md` |
| "legacy migration 해줘" | 레거시 → Source Bundle 이관 | `contracts/inbox_io_contract.md` §D-1 |
| "도메인 구조 검토해줘" | 확장 가드레일 후보 카운트 검증 | `AGENTS.md` |

## 입력 (Inputs)
- `<inbox>/latest_md.md` (config: `inbox.latest_md`)
- `<inbox>/raw/`, `<inbox>/attachments/`
- 제외: `<inbox>/tmp/**/*.md` (scratch, never processed)

## 단계 (Stages)
1. **Capture** — 사용자가 raw memo / 이미지 / export를 inbox에 투입.
2. **Preserve** — Source Bundle 생성, `source.md`에 원본 보존, 첨부 복사.
3. **Analyze** — Facts / Feelings / Interpretations 분리.
4. **Intake Gate** — 가치성 판단 + 라우팅 결정(`domain_intake.routing_decision`).
5. **Integrate** — 도메인 Status/Log/Reference/Topic 갱신 + Domain Integration Pass(교차 도메인 영향).
6. **Time View** — Weekly / Monthly 리뷰 갱신.
7. **Dashboard** — life/action/risk/review 보드 갱신 (Status Note 링크 게이트웨이).
8. **Manifest** — `manifest.md`에 intake/lifeadmin 메타데이터 기록.
9. **Clear** — 보존·라우팅 검증 후에만 inbox 비우기.

## 출력 (Outputs)
- Source Bundle (`source.md` / `extracted.md` / `manifest.md` / `attachments/`)
- 갱신된 도메인 노트, Weekly/Monthly, Dashboard 보드
- 사용자에게는 `prompts/process_inbox.md` §3 출력 형식으로 보고

## 불변식 (Invariants)
- Original Artifact는 절대 삭제하지 않는다.
- 모든 결론은 `Dashboard → Status → Evidence → Log → Weekly/Monthly → Source Bundle`로 역추적 가능해야 한다.
- inbox 비우기는 **마지막** 단계이며 보존 검증 후에만 수행한다.
- 출처 불명 시 임의 링크 생성 금지 → `(source 확인 필요)` 기입.
