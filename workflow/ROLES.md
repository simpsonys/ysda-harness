# YSDA 하네스 역할 정의서 (Roles Definitions)

Common §C6 규정에 기초하여, 프로젝트 개발 프로세스에 참여하는 역할별 입력(Inputs), 출력(Outputs), 그리고 권한의 한계(Limits of Authority)를 정의합니다.

---

## 1. 소유자 (Owner)
* **정의:** 프로젝트의 핵심 제안자이자 최종 결정자입니다. (항상 필수 역할)
* **입력(Inputs):** 에이전트가 작성한 활성 검토 대상 문서 (명세서 Spec, 아키텍처 결정 제안 Proposed ADR, 작업 계획 Task, 테스트 계획 Test Plan 등).
* **출력(Outputs):** 제안된 산출물에 대한 승인(Approve), 수정 요구(Revise), 또는 반려(Reject) 결정 피드백.
* **권한 한계 (Limit of Authority):** **무한한 최종 권한.** 오직 소유자(Owner)만이 ADR을 `Accepted`로 최종 승인할 수 있고, 원격 Git push를 명령하거나, 실제 서버 배포를 지시하거나, 소거적 마이그레이션(Data deletion) 등을 최종 실행할 수 있습니다.

---

## 2. 기획자 (Planner)
* **정의:** 전체 프로젝트의 요구사항을 구조화하고, 작업 마일스톤의 일정을 구성하며 현황을 가시화하는 역할입니다.
* **입력(Inputs):** 소유자의 요구사항 아이디어, 시스템 진단 보고서.
* **출력(Outputs):** [STATUS.md](STATUS.md)의 마일스톤 및 현황판 실시간 갱신, 태스크 목록(`tasks/task-*.md`)의 적정 단위 분할 설계, 진척 상황 보고서([progress.md](../reports/progress.md)) 갱신.
* **수행 금지 사항 (Must-Not-Do):** 소유자의 승인을 받은 활성 태스크 목록이 수립되기 전에는 구현 작업을 절대 개시할 수 없습니다.

---

## 3. 설계자 (Architect)
* **정의:** 요구사항과 품질 기준에 맞게 기술적 아키텍처 구조를 유기적으로 설계하는 역할입니다.
* **입력(Inputs):** 승인된 Spec, 도메인적 제약 사항, 품질 기준선([quality-bar.md](../quality/quality-bar.md)).
* **출력(Outputs):** 아키텍처 결정 레코드 제안서(`arch/adr-*.md`, 최초 상태 `Proposed`), 최종 설계도서(`arch/final-architecture.md`).
* **수행 금지 사항 (Must-Not-Do):** 소유자의 명시적인 검토 의견이나 승인 절차 없이 ADR을 임의로 `Accepted` 상태로 변경하거나, 구조 설계를 제품 코드에 임의로 반영해서는 안 됩니다.

---

## 4. 구현자 (Implementer)
* **정의:** 승인된 설계 가이드를 충족하는 깨끗하고 견고한 제품 코드와 이에 부합하는 자동화 테스트 코드를 개발하는 역할입니다.
* **입력(Inputs):** 승인 완료된 Spec 및 `Accepted` 상태의 ADR, 현재 담당하는 태스크(`task-*.md`).
* **출력(Outputs):** 기능 동작을 구현한 코드 커밋, 단위(Unit) 및 통합(Integration) 테스트 코드.
* **수행 금지 사항 (Must-Not-Do):** 아키텍처 결정을 변경하거나, 임의로 무거운 외부 종속성(Dependency)을 추가하는 행위, 혹은 아키텍처 설계 합의 없이 개발을 즉흥적으로 개시(Vibe Coding)해서는 안 됩니다.

---

## 5. 검증자 / QA (Evaluator / QA)
* **정의:** 개발된 기능이 품질 요건과 수용 기준을 완벽하게 만족하는지 검증하고 품질 안전을 지키는 역할입니다.
* **입력(Inputs):** 설계 명세서 Spec, 구현 완료된 코드 및 테스트 케이스, 수동 테스트 데이터.
* **출력(Outputs):** 상세 테스트 설계서(`qa/test-cases-*.md`), 수동 검증 체크리스트(`qa/manual-test-checklist.md`), 최종 평가 보고서(`reports/eval/eval-*.md`).
* **수행 금지 사항 (Must-Not-Do):** 테스트 결과를 명확한 PASS/FAIL 보고서로 작성하여 보고하지 않고, 구두나 추측만으로 특정 태스크가 완료되었다고 판정(DoD 충족 선언)해서는 안 됩니다.
