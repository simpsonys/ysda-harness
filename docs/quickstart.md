# 빠른 시작 가이드 (Quickstart)

## 1. 신규 프로젝트 시작 (Greenfield)

아무것도 없는 빈 상태에서 새 프로젝트를 만들 때 사용합니다. AI 모델에게 다음 프롬프트를 입력하세요:

```text
Local: D:\Project\new-project
Git: https://github.com/<owner>/<repo>.git
Purpose: 이 프로젝트가 해결하려는 목표와 성격을 1~5줄로 설명합니다.

Harness: D:\Project\YSDAHarness\standards\ysda-project-init-harness-standard.md

첨부 또는 지정한 Init Harness 기준으로 harness만 초기화해줘.
제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

**예상되는 출력 파일:**
* `AGENTS.md` (기본 작동 규칙)
* `workflow/STATUS.md` (현황 대시보드)
* `workflow/artifact-registry.md` (산출물 대장)
* 첫 번째 `spec/` 혹은 `task/` 파일 초안
* 필요한 의사결정이 있을 경우 첫 번째 Proposed 상태의 ADR 파일

---

## 2. 기존 프로젝트에 도입 (Adoption Retrofit)

이미 코드가 구현되어 있는 기존 프로젝트에 하네스 원칙을 적용할 때 사용합니다:

```text
Local: D:\Project\existing-project
Git: https://github.com/<owner>/<repo>.git
Purpose: 기존 프로젝트의 현재 목적과 유지보수 범위 설명.

Harness: D:\Project\YSDAHarness\standards\ysda-existing-project-harness-adoption-standard.md

기존 프로젝트에 harness-lite만 적용해줘.
제품 코드는 수정하지 마.
현재 구조를 분석하고 AGENTS.md, workflow/STATUS.md, artifact-registry, current-state, ADR-000 baseline만 생성/보강해줘.
결과는 한국어로 요약해줘.
```

---

## 3. 구현 단계 전환 (Implementation Goal)

하네스 초기화가 정상적으로 완료되면, 에이전트에게 실질적인 구현을 요청하는 목표 중심 작업을 지시합니다:

```text
/goal 첫 working version을 build/test 가능한 상태로 완성해줘.
성공 기준은 STATUS와 QA 문서 기준으로 판단하고, scope 확장하지 마.
실제 개인정보/원문 데이터는 repo에 저장하지 마.
remote push는 하지 마.
```

---

## 4. 문서 확장을 멈추는 시점 (Ready for Implementation)

Standard 모드 기준으로 구현(Implementation)을 바로 시작할 수 있는 안전한 게이트 상태는 다음과 같은 핵심 파일들이 존재할 때입니다:

* `AGENTS.md` (동작 규칙)
* `workflow/STATUS.md` (대시보드)
* 현재 다루고 있는 태스크에 해당하는 활성 Spec 또는 Task 파일
* 승인 완료된 핵심 아키텍처 결정서 (`Accepted` ADR)
* `arch/final-architecture.md` (최종 구조 문서)
* `quality/quality-bar.md` (품질 기준선)
* `qa/test-cases` 혹은 `qa/manual-test-checklist.md` (테스트 케이스)

이 외의 추가적인 보조 문서들은 위험도가 높지 않다면 생략 또는 연기하는 것이 프롬프트 토큰과 개발 생산성 측면에서 권장됩니다.
