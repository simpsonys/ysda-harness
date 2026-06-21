---
type: source_manifest
source_id: YYYYMMDD_HHMM_domain_short-topic
created_at: YYYY-MM-DD HH:MM
original_inbox_path: <inbox>/latest_md.md
attachment_paths:
  - <inbox>/attachments/original-attachment.ext
bundle_root: <sources>/YYYY/YYYY-MM/YYYYMMDD_HHMM_domain_short-topic
source_path: <sources>/YYYY/YYYY-MM/YYYYMMDD_HHMM_domain_short-topic/source.md
extracted_path: <sources>/YYYY/YYYY-MM/YYYYMMDD_HHMM_domain_short-topic/extracted.md
archive_refs: []
processed_into:
  - <weekly>/YYYY-Www.md
status: processed
missing_attachment_warning: ""

# Domain Intake Gate & LifeAdmin Guardrail Fields
domain_intake:
  operational_value: high / medium / low
  routing_decision: existing_domain / existing_domain_reference / existing_domain_topic / existing_domain_log / existing_domain_status / merge_existing_note / new_subdomain_candidate / new_top_level_domain_candidate / source_only_archive / user_confirmation_required
  primary_domain: family / finance / health / work_boundary / projects / learning / ysda / retirement
  secondary_domains: []
  note_type: status / log / principle / decision / risk / topic / reference / source_only
  route_reason: ""
  merge_target: ""  # e.g., <family>/생활_운영_레퍼런스.md
  new_domain_candidate: ""
  source_only_reason: ""
  user_confirmation_required: false
  
  # LifeAdmin Guardrail Watch
  lifeadmin_candidate:
    is_candidate: false
    category: identity_account / household_admin / device_equipment_specs / insurance_warranty_subscription / shopping_comparison / logistics_transport / info_links / home_infrastructure / legal_tax_admin / family_admin_tasks / personal_records
    interim_route: ""  # e.g., <family>/생활_운영_레퍼런스.md
    promotion_signal: false
    promotion_reason: ""
    future_domain_candidate: lifeadmin
---

# Source Manifest - <source_id>

## Source Identity
- source_id:
- created_at:
- original_inbox_path:

## Attachment Paths
- 

## Bundle Paths
- source.md:
- extracted.md:
- attachments/:

## Processed Into
- 

## Status
- processed / partial / blocked

## Domain Intake Gate Summary
- **Operational Value**: 
- **Routing Decision**: 
- **Primary Domain**: 
- **Route Reason**: 
- **Merge Target**: 

## LifeAdmin Guardrail Watch
- **Is Candidate**: 
- **Category**: 
- **Interim Route**: 
- **Promotion Signal**: 
- **Promotion Reason**: 

## Warnings
- missing attachment:
- OCR / extraction uncertainty:
