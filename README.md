# YSDA Work Harness

**YSDA Work Harness**는 개인의 업무를 운영하기 위한 **재사용 가능한 운영 레이어(operating layer)**입니다. 거친 업무 메모를 구조화하고, 책임·경계·회의·액션·프로젝트 가시성을 관리하며, 인지 부하를 줄입니다. `ysda-life-harness`의 안정화된 구조에서 파생되었지만, 사적 삶 노트나 Life Vault 폴더 구조에 의존하지 않습니다.

---

## 1. Work Harness란 무엇인가 / 무엇이 아닌가

**무엇인가 (What it is)** — 개인 업무 운영 레이어:
- 거친 업무 메모 캡처 · 업무 맥락 구조화 · 책임 추적 · 경계 관리
- 회의 준비 · 액션 팔로업 · 프로젝트/마일스톤 가시성 · 의사결정 기록 · 인지 부하 감소

**무엇이 아닌가 (What it is NOT)**
- 회사 데이터베이스가 아니다. 기밀 기록 덤프가 아니다.
- **Jira/Confluence/메일/캘린더/사내 이슈 트래커 같은 공식 시스템의 대체물이 아니다.**
- 공식 시스템이 진실의 원천이며, 이 harness는 그것을 **링크/식별자로 보완**하는 얇은 개인 레이어다.

> **핵심 원칙**: 기밀을 보호하고, 불필요한 민감 정보를 저장하지 않는다. 그리고 **회사 산출만 최적화하지 않는다** — 집중·건강·수면·지속가능성·장기 커리어 선택권(optionality)도 함께 보호한다. 그래서 **Work Boundary는 일급(first-class) 도메인**이다.

---

## 2. Life Harness와의 관계

`ysda-work-harness`는 `ysda-life-harness`의 Harness Core 개념을 재사용합니다 (레이아웃, 도메인 추상화, 입력 파이프라인, Traceability, Markdown-first, DB/웹앱/LLM Wiki 미도입). 도메인과 정책은 업무 맥락으로 교체했습니다. 자세한 파생 내역은 `docs/life-to-work-harness-derivation.md`.

가장 큰 차이: ① 업무 도메인(projects/meetings/decisions/…), ② **Daily Work Log 유지**(Life는 Daily 금지), ③ **confidentiality 5단계** 도입, ④ 공식 시스템 비대체 원칙.

---

## 3. Harness Core vs Work Vault

| 구분 | Harness Core (이 저장소, 공유 가능) | Work Vault (런타임 데이터, 공유 금지) |
|---|---|---|
| 내용 | 규칙/계약/템플릿/프롬프트/워크플로우/스키마/가짜 예시 | 실제 업무 노트(회의/결정/리스크/사람/프로젝트) |
| 데이터 | 없음 (`public_sample` 가짜만) | 있음 (`internal`~`restricted`) |
| 위치 | `harness/`, `examples/`, `docs/`, `tests/`, 루트 메타데이터 | `vault_config.local.yaml`의 `vault.root` 경로 |
| Git | 추적 | `.gitignore`로 제외 |

권장 모델:
```
YSDA-Work-Harness/   # 재사용 harness core, 공유 가능, 기밀 없음
YSDA-Work-Vault/     # 실제 사적 업무 볼트, 공유 금지
```

---

## 4. 저장소 구조

```text
ysda-work-harness/
├─ README.md  AGENTS.md  CHANGELOG.md  ROADMAP.md  STATUS.md
├─ harness/
│  ├─ contracts/   # inbox_io_contract (기밀 우선 라우팅)
│  ├─ schemas/     # note frontmatter 스키마 (+confidentiality)
│  ├─ templates/   # 10종 업무 노트 템플릿
│  ├─ prompts/     # process_work_inbox (12-step)
│  ├─ workflows/   # inbox_processing + operations
│  ├─ scripts/     # (기본 없음, Markdown-first)
│  └─ config/      # vault_config.example.yaml (도메인→경로 매핑)
├─ examples/       # 가짜 데이터 (public_sample)
├─ tests/          # 수동 스모크 테스트
├─ docs/           # derivation / confidentiality / domain-model / workflow / checklist
└─ .gitignore
```

### 폴더/도메인 모델 (기본 레이아웃, config로 변경 가능)
| 키 | 기본 폴더 | 용도 |
|---|---|---|
| `inbox` | `00_Inbox` | 미처리 업무 메모 큐 |
| `daily` | `10_Daily` | 일일 업무 로그 |
| `weekly` | `20_Weekly` | 주간 업무 리뷰 |
| `projects` | `30_Projects` | 프로젝트/마일스톤 |
| `meetings` | `40_Meetings` | 회의록 |
| `decisions` | `50_Decisions` | 의사결정 기록(ADR) |
| `actions` | `60_Actions` | 액션 아이템 |
| `risks` | `70_Risks` | 리스크 |
| `people` | `80_People` | 이해관계자(기본 sensitive) |
| `references` | `90_References` | 참조 |
| `work_boundary` | (일급, daily/weekly에 신호 + 필요 시 별도 파일) | 업무 경계 |

자세한 내용: `docs/domain-model.md`.

---

## 5. 워크플로우

### Inbox 처리 흐름
`inbox/latest_md.md`에 거친 메모 → "업무 inbox 정리해줘" → 12-step 파이프라인(민감도 판정 → facts/emotion/interpretation 분리 → action/decision/risk/stakeholder/project/boundary 식별 → 도메인 라우팅 → Markdown 변환 → Daily 후보) → 라우팅 검증 후 inbox 정리. (`harness/prompts/process_work_inbox.md`)

### Daily / Weekly 리뷰 흐름
- **Daily Work Log**: 무슨 일/무엇이 바뀜/후속/업무량·경계 신호를 `daily/YYYY-MM-DD.md`에 기록. (Life Harness와 달리 Daily를 **유지**한다 — 업무 맥락 추적에 유용)
- **Weekly Work Review**: daily를 모아 프로젝트 상태/결정/리스크/지연 액션/에스컬레이션 후보/다음 주 포커스 + 경계·지속가능성 섹션.

### 프로젝트/마일스톤 추적
`projects/<프로젝트>.md`에 overview/goals/scope/stakeholders/milestones/open issues/current status. 공식 이슈는 이슈키/링크로 참조.

### 회의 → 액션/결정/리스크 흐름
회의 메모 → `meetings/...` → 결정은 `decisions/`(ADR, 덮어쓰기 금지·revisit trigger), 액션은 `action_board.md`/`actions/`(owner·due·next), 리스크는 `risk_board.md` 또는 `risks/`(escalation 조건).

### Work Boundary 처리
과부하·반복 인터럽트·책임 모호·무리한 기대·건강/수면 리스크를 감지하면 신호를 daily/weekly에 남기고 중대 시 `work_boundary_note`로 분리. 구체적 경계 액션(거절/위임/재협상/일정 보호)을 도출하고, 건강·지속가능성 침해 시 강하게 경고한다. 자세히는 `docs/workflow-overview.md`, `harness/workflows/operations.md`.

---

## 6. Confidentiality 규칙

모든 노트 frontmatter에 등급을 둔다: `public_sample | personal_work | internal | sensitive | restricted` (기본 `internal`). 모호하면 보수적 상위 등급 + `review: required`.
- 실고객/임직원 개인정보, 미공개 제품, 자격증명, 민감 내부 URL 본문, 기밀 지표, 법무 민감 자료, 사내 기밀 원문은 저장하지 않거나 최소화한다.
- `restricted`는 verbatim 보존 금지 — 운영 최소 구조만.
- 사람 노트는 기본 `sensitive`, 실명 대신 역할/별칭.
전체 정책: `docs/confidentiality-policy.md`.

---

## 7. 로컬 설정 모델

```bash
cp harness/config/vault_config.example.yaml vault_config.local.yaml
# vault.root, domains[*].path, default_confidentiality 수정
```
`vault_config.local.yaml`은 `.gitignore` 대상이며 절대 커밋하지 않는다. harness 규칙은 폴더명이 아닌 **도메인 키**로 동작한다.

---

## 8. 가짜 예시 만들기 (Sanitized examples)

공유용 예시는 실제 노트를 복사하지 말고 **새 가짜 데이터로 재작성**한다 (실명→별칭, 수치→가짜, 고객/제품/URL 제거) → `confidentiality: public_sample`로 `examples/`에만 둔다. 워크플로우: `harness/workflows/operations.md` §8.

---

## 9. 도메인 진화 (하드코딩 없이)

폴더 추가/이름변경/병합은 `vault_config`의 `domains` 매핑만 수정한다. 새 도메인 추가 시 README/AGENTS/config/contracts/prompts/templates/schemas/examples/tests를 **동일 작업 내에서** 동기화한다. 규칙·프롬프트는 절대 폴더명을 하드코딩하지 않는다.

---

## 10. 공식 회사 시스템과의 차이

| | 공식 시스템(Jira/Confluence/메일/캘린더) | Work Harness |
|---|---|---|
| 역할 | 진실의 원천, 협업/감사 기록 | 개인 운영·맥락·경계·후속 레이어 |
| 데이터 | 회사 소유, 권한 관리 | 개인 로컬, 기밀 최소화 |
| 원문 | 보관 | **링크/식별자로 참조** (복제 금지) |

Work Harness는 이들을 대체하지 않고 개인의 인지 부하를 줄이는 보조 레이어로만 작동합니다.
