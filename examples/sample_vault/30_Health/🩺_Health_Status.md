---
type: domain_status
domain: [health]
updated: 2026-06-12
status: active
source_type: [weekly_review, domain_log]
related_notes: ["[[🩺_Health_Log]]"]
---

# 🩺 Health Status (SAMPLE)

## 1. 한눈에 보기
| 항목 | 현재 상태 | 신호 | 다음 판단 |
|---|---|---|---|
| 수면 | 취침 지연(1시+) | ⚠️ | 24시 이전 취침 |
| 스트레스 | 업무 부하 보통 | 🟡 | 회의 수 줄이기 |

## 2. Mermaid Overview
```mermaid
graph TD
    A[업무 과부하] --> B[취침 지연]
    B --> C[주간 피로 누적]
    C --> D{경계 설정 필요}
```

## 7. 수집 근거 (Evidence)
- [2026-06-12] `[[🩺_Health_Log]]`
- [2026-06-12] `[[20_Weekly/2026-W24]]`
