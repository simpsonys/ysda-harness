---
type: harness_doc
scope: startup_dashboard
status: stable
---

# Obsidian Startup Dashboard Setup

이 문서는 Private Vault에서 매일 처음 열리는 Life Cockpit을 구성하는 원칙입니다. Harness Core는 개인 데이터를 포함하지 않으며, 실제 카드 내용은 각 vault의 Status/Log/Weekly/Source Bundle에서 생성합니다.

---

## 1. 목표

Startup Dashboard는 투자 모니터나 최근 파일 목록이 아니라 **삶의 우선순위를 몇 초 안에 재확인하는 cockpit**입니다.

상단 판단 순서:

```text
Health / Sleep → Family / Recovery → Freedom / Finance → Projects → Work Boundary
```

---

## 2. 권장 레이아웃

```text
Top    = Today / Next 3 / Attention
Middle = Life system / domains / navigation
Bottom = Market or optional reference chart
```

상단 카드는 반드시 분리합니다.

| 카드 | 목적 | 원칙 |
|---|---|---|
| `Today` | 날짜, 주차, 날씨/상태, 오늘의 우선순위 | 오른쪽 `Next 3 + Attention` 전체 높이에 맞춤 |
| `Next 3` | 지금 실제로 실행할 3개 이하의 항목 | 프로젝트 backlog가 아니라 오늘/이번 주 핵심만 표시 |
| `Attention` | 건강/재정/업무경계 등 놓치면 안 되는 3개 이하 신호 | 3개 항목이 잘리지 않도록 독립 카드로 유지 |

`Today` 카드에 quote를 넣는 경우, 사용자의 회복·경계·자유 우선순위와 연결되는 짧은 문장만 사용합니다.

---

## 3. 사용자-facing 상태 문구

내부 상태값은 사용자 화면의 주요 문구로 노출하지 않습니다.

| 피할 문구 | 권장 문구 |
|---|---|
| `fresh` | `Last updated YYYY-MM-DD HH:mm KST · Weather data updated` |
| `stale` | `Last updated YYYY-MM-DD HH:mm KST · Weather update failed; fallback guidance shown` |
| inline code pill | 일반 굵은 텍스트 또는 짧은 문장 |

상태값(`fresh`, `partial`, `stale-cache`, `stale`)은 generated snapshot의 frontmatter, cache, log처럼 기계가 읽는 계층에만 남깁니다.

---

## 4. Generated Snapshot 계층

추천 계층:

```text
_dashboard/
├─ life_dashboard.canvas       # 시각 cockpit
├─ life_dashboard.md           # fallback/index
└─ generated/
   ├─ today_snapshot.md        # audit/source/fallback
   ├─ market_snapshot.md       # optional
   ├─ startup_update_log.md    # launcher/updater log
   └─ market_chart_30d.md      # optional chart wrapper
```

`today_snapshot.md`와 `market_snapshot.md`는 audit/source/fallback layer입니다. Canvas의 Today/Market 카드는 파일 preview가 아니라 updater 또는 에이전트가 생성한 Canvas text node가 될 수 있습니다.

---

## 5. Public Harness 안전 규칙

- sample dashboard에는 가짜 데이터만 사용합니다.
- 실제 날씨, 금융, 건강, 가족, 회사 데이터는 Harness Core에 넣지 않습니다.
- 절대 경로와 개인 vault 이름을 문서/샘플에 하드코딩하지 않습니다.
- 실제 자동화 스크립트를 추가할 경우 `harness/scripts/README.md`의 선택적 스크립트 원칙을 따릅니다.
