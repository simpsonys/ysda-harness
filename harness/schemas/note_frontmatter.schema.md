---
type: harness_schema
name: note_frontmatter.schema
status: stable
---

# Schema: Note Frontmatter

도메인 노트 및 Time View 노트의 frontmatter 공통 스키마입니다. 보일러플레이트는 `templates/`의 각 템플릿을 참조하십시오.

## `domain_status` (Status Note)
| Field | Type | Notes |
| :--- | :--- | :--- |
| `type` | const `domain_status` | |
| `domain` | list[domain-key] | 예: `[health]` |
| `updated` | date | `YYYY-MM-DD` |
| `status` | enum | `active` \| `paused` \| `archived` |
| `source_type` | list[enum] | `weekly_review` \| `monthly_review` \| `domain_log` \| `raw_archive` |
| `related_notes` | list[link] | |

본문 필수 섹션: 최상단 상태 표 또는 Mermaid, 최하단 `## 수집 근거 (Evidence)`.

## `domain_log` (Log Note)
| Field | Type | Notes |
| :--- | :--- | :--- |
| `type` | const `domain_log` | |
| `domain` | list[domain-key] | |
| `updated` | date | |
| `append_only` | const `true` | 기존 행 수정 금지 |
| `source_type` | list[enum] | `weekly_review` \| `monthly_review` \| `raw_archive` \| `legacy` |

본문: 날짜·출처·관찰/사건·판단·Source Link 컬럼을 가진 append-only 표.

## `weekly_review`
| Field | Type | Notes |
| :--- | :--- | :--- |
| `type` | const `weekly_review` | |
| `week` | string | `YYYY-Www` |
| `status` | enum | `draft` \| `final` |
| `domain` | list[domain-key] | |
| `source` | list[enum] | `inbox` \| `legacy` \| `domain_logs` |
| `raw_refs` | list[link] | Source Bundle 역추적 링크 |

## `monthly_review`
| Field | Type | Notes |
| :--- | :--- | :--- |
| `type` | const `monthly_review` | |
| `month` | string | `YYYY-MM` |
| `weekly_refs` | list[link] | 연결된 주간 리뷰 |

## `extracted` (Extracted Raw Markdown)
| Field | Type | Notes |
| :--- | :--- | :--- |
| `type` | const `extracted` | |
| `domain` | domain-key | |
| `source_type` | enum | `image` \| `pdf` \| `spreadsheet` \| `screenshot` \| `text` |
| `artifact_refs` | list[path] | 원본 아티팩트 링크 (필수) |
| `extraction_status` | enum | `complete` \| `partial` \| `uncertain` |
| `processed_into` | list[path] | |
