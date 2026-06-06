# YSDA 하네스 질의응답 로그 (Q&A Log)

개발자 건망증을 방지하기 위해 프로젝트 핵심 의사결정 및 소유자 피드백 합의 내역을 영구히 아카이빙합니다 (Common §C11).

---

## 2026-06-06 세션 기록 (v2.8.9 closure)

### Q1: v2.8.9 구현은 끝났는데 왜 STATUS/ADR/task가 "진행 중·미승인"으로 남아 있었습니까?
* **답변:** 버전 스탬프(`harness-version.json`, `AGENTS.md` 미러, 표준 헤더)가 거버넌스/closure 계층보다 앞서 박혔기 때문입니다. ADR-010이 `Proposed`인 채 구현이 들어가 ADR 게이트(ROLES/IO-CONTRACT/§C9) 순서가 역전됐고, task-004 DoD·STATUS·progress·qna·traceability·registry가 닫히지 않았습니다. 이번 closure pass에서 ADR-010을 Accepted로, task-004를 Done으로 닫고 추적 문서를 v2.8.9로 맞췄습니다.
* **관련 문서:** Common §C9, [ADR-010](../arch/adr-010-v2.8.9-artifact-registry-streaming.md), ROLES.md, IO-CONTRACT.md.

### Q2: 같은 drift가 반복되지 않게 자동으로 막을 방법은?
* **답변:** `ysdadev check`에 release/version 일관성 게이트를 추가했습니다. 현재 `harness_version`에 대응하는 ADR이 `Accepted`인지, traceability-matrix/artifact-registry/progress/evolution-history가 현재 버전을 반영하는지를 커밋 전에 검사합니다. 버전만 올리고 승인/추적이 비면 `check`가 ERROR로 떨어집니다.
* **관련 문서:** Common §C9 (Artifact Closure Gate — Freshness Pass), `scripts/ysdadev.py` `check_release_consistency`.

### Q3: v2.8.9 단위 테스트가 깨져 있던 이유는?
* **답변:** v2.8.9에서 `list`를 capability registry 기반으로 바꾸면서 `--json` 페이로드 키가 `name`→`canonical_name`으로, 기본 `list`는 `supported` 명령만 노출하도록 바뀌었는데 테스트가 구(舊) contract를 그대로 단언하고 있었습니다. 도구 동작이 의도된 v2.8.9 contract이므로 테스트를 그 기준으로 정정했습니다(`--all`은 전체, 기본은 supported, `--json`은 full registry).
* **관련 문서:** [ADR-010](../arch/adr-010-v2.8.9-artifact-registry-streaming.md), `tests/test_ysdadev.py`.

---

## 2026-06-03 세션 기록

### Q1: `ysdadev list` 누락 drift는 어떻게 방지합니까?
* **답변:** `ysdadev list`와 `list --json`은 `scripts/ysdadev.py`의 execution registry에서 렌더링하고, `.ysda-harness/devtool.json` 및 `.ysda-harness/devtool.md`와의 drift는 테스트로 검증합니다.
* **관련 문서:** Common §C25, [ADR-009](../arch/adr-009-v2.8.8-diagnostics-list-registry.md).

### Q2: 실패 조사 로그는 어디에 남겨야 합니까?
* **답변:** raw diagnostic bundle은 Git ignored transient path인 `.ysda-harness/run/diagnostics/` 아래에만 생성합니다. durable 기록이 필요하면 redaction된 요약만 `reports/` 계열 문서에 남깁니다.
* **관련 문서:** Common §C25, [Spec-001](../specs/spec-001-v2.8.8-diagnostics-list-registry.md).

---

## 2026-05-31 세션 기록

### Q1: canonical 표준 저장소 자체의 스냅샷은 어떻게 관리합니까?
* **답변:** 본 `ysda-harness` 레포지토리는 규격서의 원천 생산지이므로, `.ysda-harness/` 밑에 별도의 규격 파일 사본을 복제해두지 않습니다. 대신 `.ysda-harness/harness-version.json` 파일이 루트의 `standards/` 경로를 직접 가리키도록 설정하는 **자체 호스팅(Self-Hosted) 방식**을 적용합니다.
* **관련 문서:** Common §C30 (Canonical Harness Repository Maintenance), [ADR-006](../arch/adr-006-self-apply-harness-to-canonical-repo.md).

### Q2: 템플릿 정리 시 과거 개발 역사의 유실을 막으려면 어떻게 해야 합니까?
* **답변:** 과거 `templates/` 하위에 방치되어 있던 구버전의 파일들은 active tree에서 삭제하지만, 삭제를 수행하기 직전에 현재 상태 전체를 로컬 Git에 스냅샷 커밋(`chore: snapshot harness workspace before v2.8.5 cleanup`)으로 먼저 저장합니다. 이를 통해 활성 작업 공간은 극도로 간결하게 청소되면서도, 과거 규격 내용은 언제든지 Git 기록을 통해 안전하게 역추적할 수 있습니다.
* **관련 문서:** Common §C3, §C30, [ADR-005](../arch/adr-005-git-history-over-versioned-file-hoarding.md).

### Q3: AI 동작 규칙서인 `AGENTS.md` 파일도 한글화해야 합니까?
* **답변:** 아니오. `AGENTS.md` 파일은 사람이 읽기보다는 AI 에이전트가 런타임에 직접 구문 파싱하는 런타임 규칙 파일이므로, 문맥 충돌이나 파싱 오작동을 원천 방지하기 위해 **영문 상태를 고정하여 유지**합니다. 
* **관련 문서:** Common §C24.
