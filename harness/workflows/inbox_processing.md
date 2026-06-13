---
type: harness_workflow
name: inbox_processing
status: stable
---

# Workflow: Inbox → Structured Note

사용자가 "업무 inbox 정리해줘"라고 지시했을 때 실행되는 핵심 워크플로우.

## Trigger
| 명령어 | 실행 | 참조 |
| :--- | :--- | :--- |
| "업무 inbox 정리해줘" | 12-step work pipeline | `prompts/process_work_inbox.md`, `contracts/inbox_io_contract.md` |

## Input
- `<inbox>/latest_md.md` (config: `inbox.latest_md`)
- 제외: `<inbox>/tmp/**/*.md` (scratch)

## Stages
1. **Confidentiality 판정** — 분석 전에 민감도부터 (`docs/confidentiality-policy.md`).
2. **분리** — facts / emotion / interpretation.
3. **추출** — actions / decisions / risks / stakeholders.
4. **연관** — project / milestone / boundary signal.
5. **라우팅** — work 도메인 배정 (`inbox_io_contract.md` §3).
6. **변환** — 템플릿 기반 Obsidian Markdown + frontmatter(`confidentiality` 필수).
7. **Daily 후보** — 유용하면 Daily Work Log 항목 생성.
8. **Clear** — 라우팅 검증 후 inbox 비우기 (sensitive/restricted 원문 방치 금지).

## Invariants
- 공식 시스템(Jira/Confluence/메일) 원문 복제 금지 → 링크/이슈키 참조.
- `restricted`는 verbatim 보존 금지.
- 모호하면 `review: required` + 보수적 민감도.
- 회사 산출만 최적화하지 않는다 — 경계/건강 신호를 항상 함께 본다.
