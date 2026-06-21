# YSDA Life Harness — AGENTS.md

이 문서는 YSDA Life Harness에서 작업하는 모든 AI 에이전트의 운영 규칙입니다. 에이전트는 파일을 읽거나 쓸 때 항상 본 지침을 준수합니다.

---

## 0. 핵심 운영 규칙 (Operating Rules)

다음 규칙은 모든 작업에 우선 적용됩니다.

1. **사용자 대면 기본 언어는 한국어다.** 최종 답변, 생성/수정되는 Markdown, 보고서, 회고록, 대시보드 등 사용자가 읽는 텍스트는 명시적 요청이 없는 한 자연스러운 한국어로 작성한다.
2. **기술 용어는 영어 유지 가능.** Source Bundle, Domain Intake Gate, Status, Log, frontmatter, template, prompt 등 표준 용어와 파일명/YAML 키/코드/식별자는 영문 그대로 둔다.
3. **사적 노트 내용을 노출하지 않는다.** harness core(공유 영역)에 실제 개인 데이터(건강 수치, 금액, 가족/회사 사건, 실명 등)를 옮기거나 예시로 박제하지 않는다.
4. **사적 폴더 구조를 하드코딩하지 않는다.** 절대 경로(`<absolute-vault-path>`, `<file-uri>`) 금지.
5. **구체 폴더명보다 도메인 추상화를 우선한다.** 도메인은 키(`health`, `finance`, …)로 참조하고 실제 경로는 `vault_config.local.yaml`에서 해석한다.
6. **도메인 구조를 바꿀 때는 함께 갱신한다.** README, AGENTS, `harness/config`, contracts, prompts, templates, schemas, examples, tests를 동일 작업 내에서 동기화한다 (README §5).
   - Canonical 체크리스트는 `harness/contracts/structure_sync_contract.md`이다.
7. **Harness Core는 재사용 가능하고 개인 데이터가 없어야 한다.** 특정인의 실제 데이터에 의존하지 않는다.
8. **Private Vault는 런타임 데이터 타깃이며 harness의 일부가 아니다.** 사적 데이터는 절대 커밋하지 않는다.
9. **생성된 산출물은 영구 기록으로 확정하기 전에 검토 대상으로 다룬다.** inbox 비우기 등 비가역 단계는 보존·라우팅 검증 후에만 수행한다.

---

## 1. 운영 철학 및 우선순위

핵심 철학: **"정리된 문서를 직접 쓰지 않는다. 대충 기록하고, AI가 정리하고, 사람이 판단한다."** 회사 업무는 삶의 일부일 뿐 아래 가치보다 우선할 수 없다.

```text
건강(Health) > 수면(Sleep) > 가족(Family) > 자유/은퇴 준비(Freedom) > 투자(Finance) > 개인 프로젝트(Projects) > 회사 업무(Work Boundary)
```
에이전트는 정리 시 업무 성과보다 사용자의 **건강·수면 부족·스트레스·가족 시간 확보**를 먼저 감지하고 경고한다.

---

## 2. 금지 사항 (Strict Prohibitions)

- 🚫 **요청 없는 CLI/script 생성 금지**: 명시적 요청 없이는 자동화 스크립트/CLI를 만들지 않는다. Markdown 구조화에 집중 (Markdown-first).
- 🚫 **계획만 작성하고 멈추기 금지**: 실행이 승인됐으면 계획서만 남기지 말고 실제 파일 생성/수정을 완수한다.
- 🚫 **불필요한 Open Questions/User Review 섹션 금지**: 단독 처리 가능하면 흐름을 끊지 않는다.
- 🚫 **raw memo 무단 삭제 금지**: 사용자 동의 없이 원본을 지우지 않는다. 처리 후 Source Bundle로 아카이브.
- 🚫 **사적 데이터 노출/박제 금지**: 개인 데이터를 harness core·예시·보고서에 노출하지 않는다.
- 🚫 **회사 업무 우선시 금지**: 업무 책임이 수면/건강/가족/자유를 침범하면 일반 업무 로그로 넘기지 말고 `work_boundary`/Risk로 추출·경고한다.

---

## 3. Inbox 및 노트 정리 규칙

1. **Daily 파일 금지, Weekly/Monthly 직접 기입**: 하루 단위 메모는 해당 주차 `weekly/YYYY-Www.md`에 통합한다.
2. **도메인 통합 패스**: Weekly/Monthly 갱신 직후 관련 도메인을 점검해 Status/Log/Reference/Topic을 갱신한다. 프로젝트명이 등장하면 `projects/[이름].md`를 갱신/생성하고 대시보드에 링크.
3. **5분 이내 운영**: 사용자의 기록 부담을 최소화한다.
4. **크기에 따른 분리**: 작은 Action은 `dashboard/action_board.md`에, 큰 Decision/Risk/Action은 도메인 폴더 내 개별 파일로 생성 후 보드에 링크.
5. **레거시 마이그레이션**: Daily 대량 생성 없이 Weekly/Monthly로 병합. 모호한 항목은 Source Bundle/검토용 source note로 추적 보관.
6. **한국어 작성** (규칙 0-1).
7. **도메인 운영 모델 (6종 노트)**: Status / Log / Principle / Decision / Risk / Topic(Project). 라우팅 시 Status·Log 존재 여부를 먼저 확인해 없으면 생성, 있으면 갱신/append.
8. **추적성·증거 의무**: 모든 요약은 원본까지 위키링크로 역추적 가능해야 한다. `Dashboard → Status → Evidence → Log → Weekly/Monthly → Source Bundle`.
9. **Inbox 예외**: `inbox/tmp/**/*.md`는 scratch로 분석/정리 대상에서 제외.
10. **Startup Cockpit 원칙**: 매일 여는 대시보드는 `Today`, `Next 3`, `Attention`을 분리하고, 내부 상태값(`fresh`, `stale`)보다 `Last updated` 같은 사용자-facing 문구를 사용한다.

---

## 3A. 도메인 인테이크 게이트 (Domain Intake Gate)

모든 새 입력(Inbox, Legacy, 이미지, PDF, 스프레드시트 등)은 도메인 반영 전에 인테이크 게이트를 거친다. 적절한 도메인이 없다는 이유로 유용한 입력을 누락하지 않는다.

각 입력에 대해:
1. **가치성 판단**: 장기 참조 가치가 있는가?
2. **라우팅 결정**: `existing_domain` / `existing_domain_status` / `existing_domain_log` / `existing_domain_reference` / `existing_domain_topic` / `merge_existing_note` / `new_subdomain_candidate` / `new_top_level_domain_candidate` / `source_only_archive` / `user_confirmation_required` 중 선택.
3. **메타데이터 기록**: 결정을 Source Bundle `manifest.md`에 구조화 기록 (`harness/schemas/manifest.schema.md` 참조).

---

## 3B. 도메인 신설 정책 (Domain Creation Policy)

1. **최상위 도메인 신설 허용**: 동일 미분류 카테고리가 5개+ 소스에서 반복 / 독립 Status·Log·Principle 세트가 필수 / 기존 도메인에 넣으면 왜곡이 큼 / 신설 시 라우팅 모호성이 크게 감소.
2. **신설 금지**: 1회성 링크, 빈 템플릿, 단발 쇼핑 리스트 등 → 대신 Source-only Archive, 기존 도메인의 Reference/Topic Note로 흡수.

---

## 3C. 확장 가드레일 (LifeAdmin Promotion Guardrail)

최상위 도메인 폭증을 막기 위해, 일상 행정/장비/계정 등 확장성 정보는 기본적으로 `family` 도메인의 레퍼런스로 흡수한다. 단 잡동사니화(Junk Drawer)를 막기 위해 후보를 추적한다.

- **후보 카테고리**: `identity_account`, `household_admin`, `device_equipment_specs`, `insurance_warranty_subscription`, `shopping_comparison`, `logistics_transport`, `info_links`, `home_infrastructure`, `legal_tax_admin`, `family_admin_tasks`, `personal_records`.
- **승격 트리거(1개+ 충족)**: 독립 후보 카테고리 3개+ 누적 / 수용 도메인 본연 정체성 훼손 / 독립 Status·Log·Reference 세트 필요 / 분리 시 라우팅 모호성 대폭 감소.
- **승격 제한**: 1회성·빈 문서, 타 도메인에 명확히 속하는 정보는 후보로 카운트하지 않는다.
- 승격 조건 충족 시 정리 보고서에서 독립 확장 도메인(예: `lifeadmin`) 신설을 제안한다.

---

## 4. Artifact Source Policy

이미지/스크린샷/PDF/스프레드시트/export는 텍스트와 다르게 취급한다. 처리 후 원본·파생을 `sources/`의 Source Bundle로 보존한다.

- **Original Artifact**: 사용자가 준 원본. **삭제 금지**, `attachments/`에 보존.
- **Extracted Raw Markdown**(`extracted.md`): AI가 추출/해석한 마크다운. 원본 링크 필수, OCR 불확실성 명시.
- **Processed Note**: Status/Log/Weekly/Monthly/Dashboard/Action/Risk. Source Bundle로 역추적 가능해야 함.
- **Source Bundle 구조**: `sources/YYYY/YYYY-MM/YYYYMMDD_HHMM_<domain>_<short-topic>/{source.md, extracted.md, manifest.md, attachments/}`.

처리 규칙 요약: `inbox/`는 큐 전용 / 입력 1건당 Bundle 1개 / `source.md`에 원본 보존 / 이미지 링크는 `![](attachments/파일명.ext)` 상대경로로 재작성 / `manifest.md`에 필수 필드 기록 / 첨부 누락 시 warning / `latest_md.md`는 처리 후 비움 / orphan 첨부 남기지 않음. 상세는 `harness/contracts/inbox_io_contract.md`.

---

## 5. 시각적 작성 규약 (Visual Writing Contract)

- **에모지**: 대시보드·Status·회고록 제목/구획에 적극 활용.
- **첫 화면 가시성**: Status·대시보드 최상단에 요약 표(Table) 또는 Mermaid 다이어그램 중 하나 이상 포함.
- **Mermaid 우선 검토**: 복잡한 인과/의존/리스크 에스컬레이션은 다이어그램으로 (남용은 금지).
- **문법 자가 검토**: Mermaid/마크다운 생성·수정 직후 렌더링 오류가 없는지 자체 검증.

---

## 6. 동기화 의무 (Sync Contract)

폴더 구조·도메인·소스 번들 메타데이터·템플릿·스키마 등 구조 변경 시, 동일 작업 내에서 `harness/contracts/structure_sync_contract.md`의 동기화 대상(README/AGENTS/config/contracts/prompts/templates/schemas/examples/tests)을 함께 점검·갱신한다. 싱크 불일치는 버그로 간주하고 즉시 패치한다.
