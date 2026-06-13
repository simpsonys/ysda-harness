# Domain Model

Work Harness의 도메인은 **키(key)** 로 참조하며 실제 폴더는 `vault_config.local.yaml`에서 해석합니다. 폴더명은 고정이 아닙니다.

## 도메인 (기본 레이아웃)
| 키 | 기본 폴더 | 노트 타입 | 핵심 필드 |
| :--- | :--- | :--- | :--- |
| `inbox` | `00_Inbox` | (raw 큐) | latest_md.md |
| `daily` | `10_Daily` | `daily_work_log` | what happened/changed/follow-up, workload, boundary_signal |
| `weekly` | `20_Weekly` | `weekly_work_review` | project status, decisions, risks, delayed actions, escalation, next focus |
| `projects` | `30_Projects` | `project_note` | overview, goals, scope, stakeholders, milestones, open issues, status |
| `meetings` | `40_Meetings` | `meeting_note` | purpose, attendees, summary, decisions, action items, follow-up |
| `decisions` | `50_Decisions` | `decision_record` | context, decision, alternatives, trade-offs, consequences, revisit trigger |
| `actions` | `60_Actions` | `action_item` | task, owner, due, status, source, next step |
| `risks` | `70_Risks` | `risk_note` | risk, cause, impact, probability, severity, mitigation, escalation |
| `people` | `80_People` | `stakeholder_note` | role, comm preference, expectation, alignment (기본 sensitive) |
| `references` | `90_References` | `reference_note` | summary, link, key points, applicability, related projects |
| (cross) | `_dashboard` | focus/action/risk boards | 현재 포커스 진입점 |

## Work Boundary (first-class)
`work_boundary`는 별도 폴더가 없어도 **일급 도메인**으로 취급한다. 신호는 `daily`/`weekly`에 기록하고, 중대한 경우 `work_boundary_note` 파일로 분리한다. 과부하·반복 인터럽트·책임 모호·무리한 기대·건강/수면 리스크를 추적하고 구체적 경계 액션을 도출한다.

## 도메인 진화 (Evolving without hard-coding)
- 폴더 추가/이름변경/병합은 `vault_config`의 `domains` 매핑만 수정한다.
- 새 도메인 추가 시 README, AGENTS, `config`, contracts, prompts, templates, schemas, examples, tests를 **동일 작업 내에서** 동기화한다.
- 규칙·프롬프트는 절대 폴더명을 하드코딩하지 않고 키로 참조한다.

## 공식 시스템과의 관계
이 모델은 Jira(이슈), Confluence(문서), 캘린더, 메일을 **대체하지 않는다.** 그것들이 진실의 원천(source of truth)이며, harness는 개인 운영·맥락·경계·후속을 위한 얇은 레이어로서 링크/식별자로 연결한다.
