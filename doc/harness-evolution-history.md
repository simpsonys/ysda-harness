# YSDA 하네스 진화 이력 (Harness Evolution History)

본 문서는 YSDA 하네스의 주요 설계 방향성 변화를 요약한 가독성 중심의 기록입니다. 구체적인 과거 시점의 파일 내용들은 활성 작업 트리를 어지럽히지 않고 Git 커밋 이력을 통해 안전하게 관리됩니다.

---

## v2.6 — 수명 주기 기초 (Lifecycle Foundation)
* **주요 내용:** AI 협업 수명 주기의 뼈대를 최초 확립했습니다. 에이전트 런타임 규칙 파일(`AGENTS.md`), 역할 경계 계약서(ROLES/IO-CONTRACT), Spec/ADR/Task 작성 규칙, 품질 기준선(Quality-bar), 요구사항 추적 격자 표, 수동 검증 체크리스트 및 DevTool의 명령어 규격을 정의했습니다.
* **핵심 철학:** AI 지원 개발물은 단순 코드 결과물뿐 아니라, 그 뒤에 숨겨진 **추적 가능한 결정 기록**을 반드시 저장소에 남겨두어야 한다는 것입니다.

---

## v2.7 — 실행 마찰력 튜닝 (Execution-Friction Tuning)
* **주요 내용:** 낮은 위험도의 개인용 소규모 프로젝트를 개발할 때 생산성이 저하되는 현상을 막기 위해 **Fast MVP** 예외 규정을 전격 도입했습니다.
* **조정 사항:**
  * 사용자 체감 마일스톤은 굵직하게 가져가고, 개별 커밋/롤백 단위인 Task는 작게 분할하여 실행 마찰을 완화했습니다.
  * 불필요하게 늘어지는 개념 문서화와 Q&A 기록을 정제하여 소음을 낮췄습니다.
  * monorepo 전체를 관장하는 무거운 글로벌 DevTool 오케스트레이터 방식을 지양하고, 개별 프로젝트 로컬 어댑터 구조를 권장하기 시작했습니다.

---

## v2.8.2 — Common Core와 Mode 어댑터 분리
* **주요 내용:** 공통으로 적용되는 규칙들을 `ysda-harness-common.md` (Common Core)로 한곳에 추출했습니다.
* **의의:** Greenfield 신규 초기화용(`Init`) 표준과 기존 프로젝트 retrofitting용(`Adoption`) 표준이 서로 중복되면서 발생하는 문서 관리상의 불일치(Drift) 문제를 근본적으로 해결했습니다.

---

## v2.8.3 — 프로젝트 로컬 ysdadev 정착 및 글로벌 퇴출
* **주요 내용:** 개별 프로젝트 단위의 로컬 `ysdadev`를 공식 인터페이스(Façade)로 공식화했습니다.
* **의의:** 기존 글로벌 포트폴리오 수준의 `ysdadev` 도구가 개별 프로젝트 내부 래퍼 명령어를 가려버리는(Command Shadowing) 혼선을 원천적으로 방지하기 위해 글로벌 퇴출 결정을 내렸습니다. Windows에서의 공식 명시적 실행 명령어는 `.\ysdadev.cmd <command>`로 통일되었습니다.

---

## v2.8.4 — CI/CD 빌드 산출물 보존 및 릴리즈 규칙 추가
* **주요 내용:** 프로젝트 성격에 따른 범용적인 CI/CD 빌드 산출물(Artifact) 보존 정책을 설계했습니다.
* **조정 사항:**
  * GitHub Actions 등에서 생성되는 대용량 빌드 파일은 진단용 임시 보존(3~7일)으로 처리하고, 안정적인 다운로드는 릴리즈 에셋(Release Asset)을 통해 관리하도록 이원화했습니다.
  * 안드로이드의 `debug`/`release`로 한정되어 있던 CLI 규격을 범용적인 프로파일/배포판 규격으로 승격시켜 일반 프로젝트도 동일한 혜택을 받도록 범용화했습니다.

---

## v2.8.5 — 운영 모델 단순화 및 자체 호스팅
* **주요 내용:** 인공지능 성능 향상에 맞춰, 불필요한 단일 파일 번들링(Flat Bundle) 생성을 표준 프로세스에서 제외했습니다.
* **의의:**
  * 로컬 프로젝트 하네스는 `harness-common.md`와 `harness-mode.md` 두 개의 명확한 파일 스냅샷으로만 이원화하여 직관성을 높였습니다.
  * 에이전트가 `.ysda-harness/harness-version.json` 메타데이터를 자동 갱신하도록 규칙을 명시했습니다.
  * 본 표준 저장소 자체는 과거 불필요한 버전별 백업(v1_3, v2_4, zip 등)을 활성 작업 트리에서 깨끗이 지우고, 버전 이력은 Git 히스토리와 ADR 및 본 문서로 단일화했습니다.

---

## v2.8.6 — 런타임 종료 절차 강화 및 가시성 정밀화
* **주요 내용:** 에이전트의 반복적인 실수(임시 계획 파일 생성, 작업 상태 업데이트 누락 등)를 방지하기 위한 **Artifact Closure Gate**를 도입했습니다.
* **조정 사항:**
  * **Artifact Closure Gate:** 커밋 전 Task DoD 체크, ADR 상태 업데이트, STATUS 갱신을 강제하는 하네스 게이트를 도입했습니다.
  * **임시 계획 파일 금지:** `implementation_plan.md`와 같은 일회성 임시 파일을 지양하고, 하네스 표준 산출물인 Task와 Progress 로그로 히스토리를 단일화했습니다.
  * **AGENTS.md 미러링:** 매번 길어지는 오너 프롬프트를 방지하기 위해, 핵심 런타임 워크플로우를 `AGENTS.md`에 짧게 미러링하여 에이전트가 매일 읽는 문맥으로 내장했습니다.
  * **CLI 확장:** 디바이스 연결 및 패키지 관리 명령어를 `ysdadev` 표준 규격에 추가하여 모바일/임베디드 프로젝트 지원을 강화했습니다.

---

## v2.8.7 — 무결성 및 일관성 강화 (Integrity & Consistency Pass)
* **주요 내용:** 도입 깊이와 실행 모드의 분리, `AGENTS.md` 버전 미러링 강화를 통해 하네스 운영의 무결성을 높였습니다.
* **조정 사항:**
  * **도입 깊이(Depth) 분리:** `applied_mode`와 `adoption_depth`를 분리하여 실행 축과 깊이 축의 충돌을 방지했습니다.
  * **Mirror Marker 도입:** `AGENTS.md` 상단에 Common 버전 마커를 강제하여 런타임 규칙의 노후화를 즉각 감지할 수 있게 했습니다.
  * **체크포인트 스윕(Sweep):** 특정 영역 수정 시에만 트리거되던 체크포인트가 방치되는 것을 막기 위해 마일스톤/릴리즈 경계에서의 정기 검토 규칙을 추가했습니다.
  * **Scoped 모드 보안 강화:** Scoped 번들 내 메타데이터에서 내부 인프라 경로가 유출되지 않도록 마스킹 규칙을 강화했습니다.

---

## v2.8.8 — 진단 번들 및 명령 목록 무결성 강화
* **주요 내용:** `ysdadev list`가 실제 실행 registry와 drift 나지 않도록 구조를 강화하고, 문제 조사용 diagnostics/log bundle 흐름을 표준화했습니다.
* **조정 사항:**
  * **Registry-backed list:** `ysdadev list`와 `list --json`을 실행 registry에서 렌더링하여 새 명령 추가 시 목록 누락을 테스트로 탐지합니다.
  * **Diagnostics flow:** `diagnose`, `log collect`, `log summarize <bundle>` 명령을 추가하여 read-only 진단 정보와 configured log를 prompt-ready bundle로 모읍니다.
  * **Redacted handoff:** `diagnostic-summary.md`와 `fix-request-prompt.md`를 redaction 후 생성하여 다음 AI/code-assist 세션에 안전하게 전달할 수 있게 했습니다.
  * **Transient raw logs:** raw bundle은 `.ysda-harness/run/diagnostics/` 아래 Git ignored 경로에만 생성하도록 표준화했습니다.

---

## v2.8.9 — 산출물 수명 주기 및 실시간 로그 스트리밍

* **주요 내용:** 산출물 방치(Artifact Rot)와 명령 표면(command surface)의 표준 괴리를 줄이고, 실패 재현용 실시간 로그 수집을 도입했습니다.
* **조정 사항:**
  * **Artifact Lifecycle Matrix:** 주요 하네스 산출물의 생성/변경/종료/생략 조건을 §C9에 매트릭스로 명시하고, Artifact Closure Gate에 커밋 전 Freshness Pass를 강화했습니다.
  * **ysdadev Façade & Capability Registry:** `ysdadev`가 legacy 도구의 도움말이 아니라 canonical command registry를 렌더링하도록 하고, `supported`/`unsupported`/`not_applicable` 등 capability 상태를 `devtool.json`에 모델링했습니다. `list --all`/`list --json`로 전체·기계가독 형태를 노출합니다.
  * **log stream:** 실시간 재현 로그 캡처와 graceful Ctrl+C 종료를 포함하는 `log stream` 명령을 표준/façade에 추가했습니다.
  * **Release 일관성 게이트:** `ysdadev check`가 현재 버전 ADR의 Accepted 여부와 추적 문서 freshness를 커밋 전에 검사하여, "버전만 올리고 승인·추적이 비는" drift를 자동 탐지합니다 (v2.8.9 closure pass에서 보강).
