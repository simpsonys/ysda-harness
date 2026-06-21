---
type: harness_schema
name: manifest.schema
status: stable
---

# Schema: Source Bundle `manifest.md`

모든 Source Bundle의 `manifest.md` frontmatter가 따라야 하는 필드 스키마입니다.
구체적 보일러플레이트는 `templates/source_manifest_template.md`를 참고하십시오.

## Required fields
| Field | Type | Description |
| :--- | :--- | :--- |
| `type` | const `source_manifest` | 노트 타입 식별자 |
| `source_id` | string | `YYYYMMDD_HHMM_<domain>_<short-topic>` |
| `created_at` | datetime | `YYYY-MM-DD HH:MM` |
| `original_inbox_path` | path | 원본 inbox 파일 경로 (예: `inbox.latest_md`) |
| `attachment_paths` | list[path] | 원본 첨부 경로들 |
| `bundle_root` | path | Source Bundle 루트 |
| `source_path` | path | `source.md` 경로 |
| `extracted_path` | path | `extracted.md` 경로 (없으면 빈 값) |
| `archive_refs` | list[path] | standing reference archive와 연결된 원본 코퍼스 경로 (없으면 빈 list) |
| `processed_into` | list[path] | 라우팅된 대상 노트들 |
| `status` | enum | `processed` \| `partial` \| `blocked` |
| `missing_attachment_warning` | string | 누락 첨부 경고 (없으면 `""`) |

## `domain_intake` (object, required)
| Field | Type | Values |
| :--- | :--- | :--- |
| `operational_value` | enum | `high` \| `medium` \| `low` |
| `routing_decision` | enum | `existing_domain` \| `existing_domain_reference` \| `existing_domain_topic` \| `existing_domain_log` \| `existing_domain_status` \| `merge_existing_note` \| `new_subdomain_candidate` \| `new_top_level_domain_candidate` \| `source_only_archive` \| `user_confirmation_required` |
| `primary_domain` | domain-key | `health` \| `finance` \| `family` \| `work_boundary` \| `projects` \| `learning` \| `ysda` \| `retirement` \| optional extension such as `lifeadmin` |
| `secondary_domains` | list[domain-key] | 교차 영향 도메인 |
| `note_type` | enum | `status` \| `log` \| `principle` \| `decision` \| `risk` \| `topic` \| `reference` \| `source_only` |
| `route_reason` | string | 라우팅 근거 |
| `merge_target` | path | 병합 대상 노트 (있을 경우) |
| `new_domain_candidate` | string | 신규 도메인 후보명 (있을 경우) |
| `source_only_reason` | string | source-only 사유 (해당 시 필수) |
| `user_confirmation_required` | bool | 사용자 확인 필요 여부 |

## `domain_intake.lifeadmin_candidate` (object)
| Field | Type | Values |
| :--- | :--- | :--- |
| `is_candidate` | bool | 확장(LifeAdmin) 후보 여부 |
| `category` | enum | `identity_account` \| `household_admin` \| `device_equipment_specs` \| `insurance_warranty_subscription` \| `shopping_comparison` \| `logistics_transport` \| `info_links` \| `home_infrastructure` \| `legal_tax_admin` \| `family_admin_tasks` \| `personal_records` |
| `interim_route` | path | 임시 라우팅 대상 |
| `promotion_signal` | bool | 승격 트리거 충족 여부 |
| `promotion_reason` | string | 승격 사유 |
| `future_domain_candidate` | string | 예: `lifeadmin` |
