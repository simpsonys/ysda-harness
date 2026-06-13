# Workflow Overview

사람이 읽기 위한 워크플로우 개요입니다. 에이전트가 따르는 정식 정의는 `harness/workflows/`에 있습니다.

| 워크플로우 | 입력 | 산출 | 정의 |
| :--- | :--- | :--- | :--- |
| Inbox → Structured Note | `inbox/latest_md.md` | 도메인 노트 + frontmatter | `workflows/inbox_processing.md` |
| Daily Work Log Update | 메모/하루 마감 | `daily/YYYY-MM-DD.md` | `workflows/operations.md` §1 |
| Weekly Work Review | daily 누적 | `weekly/YYYY-Www.md` | `workflows/operations.md` §2 |
| Meeting → Actions | 회의 메모 | meeting note + actions/decisions | `workflows/operations.md` §3 |
| Project Status Update | 진행/이슈 | `projects/<p>.md` 갱신 | `workflows/operations.md` §4 |
| Decision Record | 중대 결정 | ADR | `workflows/operations.md` §5 |
| Risk Escalation | 리스크 신호 | risk note/board + escalation | `workflows/operations.md` §6 |
| Work Boundary Review | 경계/과부하 신호 | boundary note + action | `workflows/operations.md` §7 |
| Sanitized Sample Generation | internal 노트 | `public_sample` 예시 | `workflows/operations.md` §8 |

## 공통 원칙
- 모든 단계에서 **민감도 판정**을 병행하고 frontmatter에 `confidentiality` 기입.
- 공식 시스템 원문 복제 금지 → 링크/이슈키.
- 회사 산출만 최적화하지 않는다 — 경계·건강·지속가능성 신호를 항상 함께 본다.
- 인사말/잡설 없이 정해진 출력 형식만 사용 (`prompts/process_work_inbox.md` §2).
