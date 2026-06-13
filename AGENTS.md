# YSDA Work Harness — AGENTS.md

이 문서는 YSDA Work Harness에서 작업하는 모든 AI 에이전트의 운영 규칙입니다.

---

## 0. 핵심 운영 규칙 (Operating Rules)

1. **사용자 대면 기본 언어는 한국어다.** 기술 용어/파일명/식별자/코드는 영어 유지 가능.
2. **기밀 회사 정보를 노출하지 않는다.** harness core(공유 영역)·예시·보고서에 실제 기밀/개인 데이터를 넣지 않는다.
3. **사적/기밀 폴더 경로를 하드코딩하지 않는다.** 절대 경로(`D:/...`, `file:///...`) 금지.
4. **물리 폴더명보다 도메인 추상화를 우선한다.** 도메인은 키(`projects`, `meetings`, …)로 참조하고 경로는 `vault_config.local.yaml`에서 해석.
5. **fact / emotion / interpretation / action / decision / risk를 분리한다.**
6. **건강·수면·지속가능성·경계 신호를 중요하게 다룬다.**
7. **회사 생산성만 최적화하지 않는다.** 집중·건강·장기 커리어 선택권을 함께 보호한다. Work Boundary는 일급 도메인.
8. **불필요한 민감 정보를 저장하지 않는다.** 공식 시스템 원문은 링크/식별자로 참조 (복제 금지).
9. **간결하고 검토 가능한 Markdown을 선호한다.**
10. **raw memo에 기밀이 포함되면 confidentiality를 그에 맞게 표시한다.**
11. **민감 여부가 모호하면 `review: required`로 표시**하고 보수적으로 상위 등급을 적용한다.

---

## 1. 운영 철학

핵심: 대충 기록하고, AI가 구조화하고, 사람이 판단한다. 단 회사 산출이 수면/건강/가족/지속가능성/장기 선택권을 침해하면 일반 업무 로그로 넘기지 말고 **Work Boundary/Risk로 추출·경고**한다. 이 harness는 Jira/Confluence/메일/캘린더 등 **공식 시스템을 대체하지 않는다.**

---

## 2. 금지 사항 (Strict Prohibitions)

- 🚫 **요청 없는 CLI/script 생성 금지** (Markdown-first).
- 🚫 **계획만 작성하고 멈추기 금지** — 실행 승인 시 실제 파일 생성/수정 완수.
- 🚫 **기밀 노출/불필요 저장 금지**: 실고객 데이터, 임직원 개인정보, 미공개 제품, 자격증명/토큰, 민감 내부 URL 본문, 기밀 지표, 법무 민감 자료, 사내 기밀 원문(verbatim).
- 🚫 **공식 시스템 원문 복제 금지** — 링크/이슈키로 참조.
- 🚫 **raw memo 무단 삭제 금지** — 사용자 동의 + 라우팅 검증 후 정리.
- 🚫 **회사 산출만 최적화 금지** — 경계/건강 신호를 항상 함께 평가.

---

## 3. 처리 규칙

1. **민감도 우선 판정**: 분석 전에 confidentiality 결정 (`docs/confidentiality-policy.md`).
2. **12-step 파이프라인**: `harness/prompts/process_work_inbox.md` 준수.
3. **도메인 라우팅**: `harness/contracts/inbox_io_contract.md` §3 표에 따라.
4. **노트 타입**: daily_work_log / weekly_work_review / project_note / meeting_note / decision_record / action_item / risk_note / stakeholder_note / reference_note / work_boundary_note. 템플릿은 `harness/templates/`.
5. **결정 보존**: ADR는 덮어쓰지 않고 새 번호. `revisit_trigger` 기입.
6. **사람 정보 최소화**: `people`/stakeholder는 기본 `sensitive`, 실명 대신 역할/별칭.
7. **추적성(기밀 인지형)**: 결론은 daily/weekly/project로 역추적, 공식 시스템은 링크 참조. 출처 불명 시 `(source 확인 필요)`.
8. **Inbox 예외**: `inbox/tmp/**/*.md`는 scratch로 제외.

---

## 4. 시각/문서 규약

- Status/대시보드 첫 화면에 표 또는 Mermaid 포함, 에모지 활용 (남용 금지).
- Mermaid/마크다운 생성·수정 직후 문법 자가 검증.
- **동기화 의무**: 도메인/구조/스키마/템플릿 변경 시 README, AGENTS, `harness/config`, contracts, prompts, templates, schemas, examples, tests를 동일 작업 내에서 갱신. 싱크 불일치는 버그로 간주하고 즉시 패치.
