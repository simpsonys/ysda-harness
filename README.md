# YSDA Life Harness

**YSDA Life Harness**는 개인 Markdown/Obsidian 볼트를 운영하기 위한 **재사용 가능한 운영 레이어(operating layer)**입니다. 규칙, 계약(contract), 템플릿, 프롬프트, 워크플로우, 스키마로 구성되며, 어떤 사적 노트 내용에도 의존하지 않습니다.

---

## 1. Harness란 무엇인가 / 무엇이 아닌가

**무엇인가 (What it is)**
- 개인 삶의 운영 체제(Life Operating System)를 굴리기 위한 **규칙·프롬프트·템플릿의 집합**.
- "대충 기록하고, AI가 정리하고, 사람은 판단한다"를 구현하는 Obsidian/Markdown-first 레이어.
- 다른 harness(예: `ysda-work-harness`)의 베이스로 재사용 가능한 공유 자산.

**무엇이 아닌가 (What it is NOT)**
- 사적 노트 데이터의 저장소가 아닙니다 (Daily/Health/Finance/Family/WorkBoundary/Retirement 본문 ❌).
- 애플리케이션·데이터베이스·서버가 아닙니다. 코드 실행기가 아닙니다.
- 특정 개인의 실제 폴더 내용·금액·건강 기록·가족/회사 사정에 의존하지 않습니다.

### 가치 우선순위 (Priority Order)
harness는 회사 업무·성과보다 다음을 먼저 보호합니다:
1. 건강(Health) · 2. 수면(Sleep) · 3. 가족(Family) · 4. 지속 가능성(Sustainability) · 5. 자유/선택권(Freedom) · 6. 재정 안정(Finance) · 7. 은퇴 준비(Retirement) · 8. 개인 프로젝트(Projects) · 9. 업무 경계(Work Boundary) · 10. 회사 업무(Company Work)

---

## 2. Harness Core vs Private Vault

| 구분 | Harness Core (이 저장소, 공유 가능) | Private Vault (런타임 데이터, 공유 금지) |
|---|---|---|
| 내용 | 규칙/계약/템플릿/프롬프트/워크플로우/스키마/예시 | 실제 Daily/Weekly/도메인 노트, 첨부, 소스 번들 |
| 개인 데이터 | 없음 (가짜 예시만) | 있음 (건강·금융·가족·업무 등) |
| 위치 | `harness/`, `examples/`, `docs/`, `tests/`, 루트 메타데이터 | `vault_config.local.yaml`의 `vault.root`가 가리키는 경로 |
| Git | 추적 | `.gitignore`로 제외 |

권장 장기 모델:
```
YSDA-Life-Harness/   # 재사용 harness core, 공유 가능, 개인 데이터 없음
YSDA-Life-Vault/     # 실제 사적 Obsidian 볼트, 공유 금지
```
현재 단계에서는 안전을 위해 사적 폴더를 **삭제하지 않고** 같은 디렉터리에 둔 채 `.gitignore`로 격리합니다. 물리적 분리 절차는 `docs/migration-private-vault-separation.md` 참조.

---

## 3. 저장소 구조

```text
ysda-life-harness/
├─ README.md            # 본 문서 (운영 매뉴얼)
├─ AGENTS.md            # AI 에이전트 운영 규칙
├─ CHANGELOG.md / ROADMAP.md / STATUS.md
├─ harness/             # ★ 재사용 Harness Core
│  ├─ contracts/        # inbox_io_contract 등 I/O·라우팅 계약
│  ├─ schemas/          # manifest / note frontmatter 스키마
│  ├─ templates/        # Weekly/Status/Log/Manifest 등 노트 템플릿
│  ├─ prompts/          # process_inbox 등 시스템 프롬프트
│  ├─ workflows/        # 워크플로우 정의
│  ├─ scripts/          # (기본 없음, Markdown-first)
│  └─ config/           # vault_config.example.yaml (도메인→경로 매핑)
├─ examples/            # 가짜 데이터 샘플
│  ├─ sample_vault/  ·  sample_inbox/  ·  sample_outputs/
├─ tests/               # 수동 스모크 테스트
├─ docs/                # 마이그레이션/체크리스트 문서
└─ .gitignore
```

### 도메인 폴더의 의미 (기본 레이아웃)
폴더명은 **고정이 아니며** `vault_config` 매핑으로 바꿀 수 있습니다. 기본 키와 용도:

| 도메인 키 | 기본 폴더 | 용도 |
|---|---|---|
| `inbox` | `00_Inbox` | 미처리 입력 큐 |
| `archive` | `04_Archive` | 계속 남길 standing reference 원본 코퍼스 |
| `sources` | `05_Sources` | 처리 완료 원본 아카이브(Source Bundle) |
| `weekly` | `20_Weekly` | 주간 회고 + 일별 통합 기입 |
| `monthly` | `25_Monthly` | 월간 거시 흐름 |
| `health` | `30_Health` | 수면·스트레스·건강 |
| `finance` | `40_Finance` | 자산·투자·세무 |
| `family` | `50_Family` | 가족·생활 행정/운영 |
| `work_boundary` | `60_WorkBoundary` | 업무 경계·통근 물류 |
| `projects` | `70_Projects` | 개인 프로젝트 |
| `learning` | `80_Learning` | 학습·도구 레퍼런스 |
| `ysda` | `90_YSDA` | 인생 철학/원칙 |
| `retirement` | `95_Retirement` | 은퇴/장기 자유 계획 |
| `legacy` | `99_Legacy` | 과거 시스템 잔재(점진 이관) |
| `dashboard` | `_dashboard` | 실시간 초점 컨트롤러 |
| `templates` | `_templates` | 노트 템플릿(런타임 사본) |
| `system` | `99_System` | 런타임용 규칙/프롬프트 사본 |

---

## 4. 워크플로우 동작 방식

1. **Capture**: 사용자가 `inbox/latest_md.md`에 생각·이미지·export를 자유롭게 던진다 (하루 5분 이내).
2. **Trigger**: "inbox 정리해줘" 등 지시.
3. **Process**: 에이전트가 17-step 파이프라인으로 원본 보존 → 사실/감정/해석 분리 → Intake Gate → 도메인 라우팅/통합 → Time View/Dashboard 갱신 → manifest 기록.
4. **Clear**: 보존·라우팅이 검증된 후에만 inbox를 비운다.

상세: `harness/workflows/inbox_processing.md`, `harness/prompts/process_inbox.md`, `harness/contracts/inbox_io_contract.md`.

### Startup Cockpit 원칙
- 매일 여는 첫 화면은 `Today / Next 3 / Attention`을 분리한 cockpit으로 구성합니다.
- `Today`는 날짜·주차·날씨/상태·우선순위·짧은 quote를 담고, 내부 상태값(`fresh`, `stale`) 대신 `Last updated ...` 같은 사용자-facing 문구를 사용합니다.
- `Next 3`는 실행 항목 3개 이하, `Attention`은 놓치면 안 되는 리스크/경계 신호 3개 이하로 제한합니다.
- 상세 setup 원칙은 `docs/obsidian_startup_dashboard_setup.md`, 가짜 예시는 `examples/sample_vault/_dashboard/life_dashboard.md`를 참조하십시오.

### Inbox 처리 핵심 규칙
- `inbox/`는 **큐**이며 보관소가 아니다. `inbox/tmp/**/*.md`는 scratch로 처리 대상에서 제외.
- 입력 1건당 **하나의 Source Bundle**(`source.md`/`extracted.md`/`manifest.md`/`attachments/`).
- Original Artifact는 절대 삭제하지 않는다.
- 모든 결론은 `Dashboard → Status → Evidence → Log → Weekly/Monthly → Source Bundle`로 역추적 가능해야 한다. 출처 불명 시 `(source 확인 필요)` 기입.

### Daily Log / Weekly / Monthly / Status / Roadmap 유지
- **Daily 파일은 생성하지 않는다.** 하루 단위 메모는 해당 주차 `weekly/YYYY-Www.md`의 주간 캘린더·일자별 메모에 직접 기입.
- **Weekly/Monthly**가 기본 운영 주기. Weekly 하단에 `Raw References`, Monthly 하단에 `Weekly References` 유지.
- **Status Note**: mutable 요약. 최상단 상태 표/Mermaid + 최하단 `## 수집 근거 (Evidence)` 필수.
- **Log Note**: append-only, 각 행에 Source Link.
- **Roadmap**(예: 프로젝트/은퇴 로드맵)은 방향·우선순위를 담는 마일스톤 노트.

---

## 5. 도메인 구조 변경 시 동기화 규칙 (중요)

도메인의 **신설/이름변경/병합/이동**이 일어나면, **같은 작업 안에서** 다음을 100% 함께 갱신해야 합니다. 어긋나면 버그로 간주하고 즉시 패치합니다.
- `README.md` (구조 개요)
- `AGENTS.md` (도메인 목록·정책)
- `harness/config/vault_config.example.yaml` (도메인→경로 매핑)
- `harness/contracts/structure_sync_contract.md` (구조 동기화 체크리스트)
- `harness/contracts/inbox_io_contract.md` (라우팅 계약)
- `harness/prompts/process_inbox.md` (시스템 프롬프트)
- `harness/templates/`, `harness/schemas/` (관련 템플릿·스키마)
- `examples/`, `tests/` (샘플·검증 시나리오)

새 도메인은 폴더명을 하드코딩하지 말고 **config의 도메인 키**로 추가하십시오.

---

## 6. 사적 노트를 커밋하면 안 되는 이유

- 사적 노트에는 건강·금융 금액·가족·업무 사건 등 민감 정보가 있으며, 외부로 push되면 캐시/인덱싱되어 삭제 후에도 남을 수 있습니다.
- harness의 가치는 **재사용성**입니다. 특정인의 실제 데이터에 의존하면 공유·파생이 불가능해집니다.
- 따라서 사적 데이터는 `.gitignore`로 격리하고, 예시가 필요하면 `examples/`의 **가짜 데이터**만 사용합니다.

---

## 7. 예시로 harness 동작 테스트하기

코드가 아닌 규칙 기반이므로 **AI 에이전트 + 가짜 데이터**로 시나리오 테스트를 수행합니다.
1. `cp harness/config/vault_config.example.yaml vault_config.local.yaml` 후 `vault.root`를 `examples/sample_vault`로 지정.
2. `examples/sample_inbox/latest_md.md`를 입력으로, `harness/prompts/process_inbox.md`를 적용해 "inbox 정리해줘" 실행.
3. 결과를 `examples/sample_outputs/`와 비교.
4. `tests/harness_smoke_test.md`의 Pass 기준 및 정적 grep 검증 수행.

---

## 8. 파생 harness 만들기 (예: `ysda-work-harness`)

이 harness는 다른 도메인용 harness의 베이스로 재사용할 수 있습니다.
1. `harness/` 전체를 새 저장소로 복사하고 루트 메타데이터(`README/AGENTS/...`)를 새 목적에 맞게 조정.
2. `vault_config.example.yaml`의 `domains`를 업무 도메인으로 교체 (예: `meetings`, `oneonone`, `decisions`, `okr`, `incidents`).
3. `contracts`/`prompts`의 가치 우선순위·라우팅 규칙을 업무 맥락으로 수정하되, 구조(Source Bundle, Intake Gate, Status/Log 운영 모델, Traceability)는 그대로 재사용.
4. `examples/`를 업무용 가짜 데이터로 교체, `tests/` 시나리오 갱신.
5. 개인/회사 기밀 데이터는 동일하게 `.gitignore`로 격리.

핵심 불변식(개인 데이터 비포함, 도메인 추상화, Traceability, Markdown-first)은 파생본에서도 유지합니다.
