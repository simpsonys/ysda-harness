---
type: harness_workflow
name: operations
status: stable
---

# Workflows: Daily / Weekly / Meeting / Project / Decision / Risk / Boundary / Sanitize

`inbox_processing.md` 외의 운영 워크플로우 모음. 모두 Markdown-first, 도메인 키 기반, confidentiality-aware.

## 1. Daily Work Log Update
- 트리거: 하루 마감 또는 메모 누적 시.
- 입력 → `templates/daily_work_log.md`로 `daily/YYYY-MM-DD.md` 생성/갱신.
- 무슨 일/무엇이 바뀜/후속/업무량·경계 신호 기록. 경계 신호 발견 시 `boundary_signal: true`.

## 2. Weekly Work Review
- 트리거: 주 마감.
- `daily/` 항목을 모아 `weekly/YYYY-Www.md` 작성 (`templates/weekly_work_review.md`).
- 프로젝트 상태/결정/리스크/지연 액션/에스컬레이션 후보/다음 주 포커스 + 경계·지속가능성 섹션.

## 3. Meeting Capture → Action Extraction
- 회의 메모 입력 → `meetings/YYYY-MM-DD_<주제>.md` (`templates/meeting_note.md`).
- 결정은 `decisions/`(ADR), 액션은 `action_board.md`/`actions/`로 분해(owner·due·next).
- 참석자는 역할/별칭, `review: required` 기본.

## 4. Project Status Update
- 프로젝트 진행/이슈 입력 → `projects/<프로젝트>.md` Current Status·Milestones·Open Issues 갱신.
- 공식 시스템은 링크/이슈키로 참조 (원문 복제 금지).

## 5. Decision Record Creation
- 중대 결정 → `decisions/ADR-YYYYMMDD-NN_<제목>.md`.
- 덮어쓰기 금지: 새 ADR 생성, 이전은 `superseded`. `revisit_trigger` 필수.

## 6. Risk Escalation
- 리스크 감지 → 경미하면 `risk_board.md` 한 줄, 치명적이면 `risks/<제목>.md`.
- `escalation_condition` 충족 시 Weekly의 에스컬레이션 후보로 올리고 owner에게 보고 제안.

## 7. Work Boundary Review
- 과부하/인터럽트/책임모호/무리한기대/건강리스크 신호 → `work_boundary/<제목>.md`.
- 구체적 boundary action(거절/위임/재협상/일정 보호) 도출. 건강·수면 침해 시 강하게 경고.
- 회사 산출보다 지속가능성·장기 선택권 우선.

## 8. Sanitized Sample Generation
- 트리거: 공유용 예시 필요 시.
- internal/sensitive 노트에서 **새 가짜 데이터**로 재작성(복사 금지): 실명→별칭, 수치/지표→가짜, 고객/제품/URL 제거.
- 결과 `confidentiality: public_sample`로 `examples/`에만 둔다. 원본 기밀은 절대 포함하지 않는다.
