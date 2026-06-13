---
type: harness_schema
name: note_frontmatter.schema
status: stable
---

# Schema: Work Note Frontmatter

모든 work 노트가 공유하는 공통 frontmatter와 타입별 필드입니다. 보일러플레이트는 `templates/`의 각 템플릿을 참조하십시오.

## 공통 필드 (Common, all note types)
| Field | Type | Notes |
| :--- | :--- | :--- |
| `type` | enum | 노트 타입 (아래 표) |
| `date` | date | `YYYY-MM-DD` |
| `domain` | domain-key | `daily` \| `weekly` \| `projects` \| `meetings` \| `decisions` \| `actions` \| `risks` \| `people` \| `references` \| `work_boundary` |
| `project` | string | 관련 프로젝트 키(있으면) |
| `status` | enum | `draft` \| `active` \| `done` \| `archived` |
| `confidentiality` | enum | `public_sample` \| `personal_work` \| `internal` \| `sensitive` \| `restricted` |
| `source` | enum | `inbox` \| `meeting` \| `manual` \| `external` |
| `review` | enum | `none` \| `required` (민감도 모호 시 `required`) |

> 민감도 미지정 시 `vault_config`의 `default_confidentiality`(=`internal`)가 적용됩니다.

## 타입별 핵심 필드
| `type` | 추가 필드 | 비고 |
| :--- | :--- | :--- |
| `daily_work_log` | `boundary_signal: bool`, `workload: low\|normal\|high\|overload` | Work Harness는 Daily를 유지 |
| `weekly_work_review` | `week: YYYY-Www`, `escalation_candidates: []` | 지연 액션·에스컬레이션 후보 추적 |
| `project_note` | `goals`, `scope`, `stakeholders: []`, `milestones: []`, `current_status` | |
| `meeting_note` | `attendees: []`(역할/별칭), `decisions: []`, `action_items: []` | 실명 최소화 |
| `decision_record` | `decision_id`, `alternatives: []`, `tradeoffs`, `consequences`, `revisit_trigger` | 덮어쓰기 금지, 새 ID |
| `action_item` | `owner`, `due`, `next_step`, `source_ref` | |
| `risk_note` | `cause`, `impact`, `probability: low\|med\|high`, `severity: low\|med\|high`, `mitigation`, `escalation_condition` | |
| `stakeholder_note` | `role`, `comm_preference`, `current_expectation`, `open_alignment` | 기본 `confidentiality: sensitive` |
| `reference_note` | `link`, `key_points: []`, `applicability`, `related_projects: []` | 기밀 URL 본문 저장 금지 |
| `work_boundary_note` | `signal_type`, `health_risk: bool`, `boundary_action`, `escalation` | first-class 도메인 |

## 검증 규칙 (Validation)
- `confidentiality`는 항상 존재해야 한다 (없으면 default 적용 + `review: required` 권장).
- `stakeholder_note`/`people`는 `sensitive` 미만이면 경고.
- `restricted` 노트는 원문(raw transcript/문서)을 본문에 담지 않는다 — 요약/구조만.
