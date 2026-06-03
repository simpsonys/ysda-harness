# YSDA Harness

> YSDA Harness is a lightweight project-start harness for AI-assisted development, ensuring traceable decisions, visible status, and testable outcomes.

본 저장소는 인공지능(AI) 코딩 에이전트와 함께 프로젝트를 진행할 때 발생할 수 있는 '방향성 상실'과 '구조적 불안정성'을 예방하기 위한 **초경량 하네스(Harness) 규격 및 템플릿** 관리용 표준 저장소입니다.

핵심 가치는 단순합니다:
> AI와 함께 개발하는 과정에서 발생하는 의사결정의 궤적을 명확히 기록하고, 누구나 진행 상황을 파악하며, 검증 가능한 결과물을 남기는 것입니다.

---

## 1. 하네스 구성 및 구조

프로젝트 루트에 아래와 같은 유기적이고 체계적인 폴더 구조를 갖추는 것을 권장합니다:

* **[AGENTS.md](AGENTS.md):** AI 코딩 에이전트가 작업할 때 준수해야 하는 동작 규칙 파일.
* **[standards/](standards/):** 하네스의 핵심 기준 문서 (Common Core, Greenfield Init, Existing Adoption).
* **[workflow/](workflow/):** 현재 개발 상황을 가시화하는 대시보드 및 역할 계약서.
  * [STATUS.md](workflow/STATUS.md) (소유자용 실시간 현황 대시보드)
  * [ROLES.md](workflow/ROLES.md) (개발 역할별 경계 설정)
  * [IO-CONTRACT.md](workflow/IO-CONTRACT.md) (단계별 산출물 계약)
  * [artifact-registry.md](workflow/artifact-registry.md) (산출물 관리 대장)
  * [traceability-matrix.md](workflow/traceability-matrix.md) (요구사항-설계-검증 추적 표)
* **[arch/](arch/):** 아키텍처 결정 레코드 (ADR) 및 최종 구조 문서.
* **[specs/](specs/):** 비자명 변경의 요구사항 및 수용 기준.
* **[quality/](quality/):** 프로젝트가 준수해야 할 최소한의 품질 수준([quality-bar.md](quality/quality-bar.md)).
* **[qa/](qa/):** 테스트 케이스 및 수동 검증 체크리스트.
* **[tasks/](tasks/):** 커밋 및 롤백이 가능한 작은 단위의 실행 태스크 목록.
* **[tests/](tests/):** 하네스 도구 및 drift 방지 검증 테스트.
* **[reports/](reports/):** 진행 로그([progress.md](reports/progress.md)) 및 결정 의문 사항 해결을 위한 [qna-log.md](reports/qna-log.md).
* **[prompts/](prompts/):** AI 협업을 즉시 재개할 수 있는 목적별 단축 프롬프트 묶음.

---

## 2. 권장 협업 모드 (Recommended Modes)

| 모드 (Mode) | 사용 사례 | 필수 산출물 | 설명 |
|---|---|---|---|
| **Lite** | 토이 프로젝트, 간단한 스크립트 | `AGENTS.md`, `STATUS.md`, `tasks/`, 수동 검증 체크리스트 | 최소한의 상태 추적으로 신속하게 진행 |
| **Standard** (권장) | 실제 서비스용 앱, 오픈소스 도구 | Lite 구성 + `spec/`, core ADRs, `quality-bar.md`, `qa/` | 일관성과 안전성을 확보하는 실무 표준 모드 |
| **Full** | 학업 과제, 특허 관련 작업, 전사적 배포 | Standard 구성 + ROLES, IO-CONTRACT, 추적성 매트릭스 | 완전한 통제와 엄격한 인증이 필요한 최고 사양 모드 |

---

## 3. 핵심 런타임 규칙 (Runtime Rule)

전체 하네스 표준서(`standards/`)는 초기 구성(bootstrap) 시에만 한 번 로드하며, **일상적인 AI 개발 작업 시에는 전체 표준을 다시 읽어 들이지 않습니다.**
에이전트는 오직 아래 핵심 실시간 파일만 조회하여 토큰 소모와 지연 시간을 최소화합니다:
1. `AGENTS.md` (동작 규칙)
2. `workflow/STATUS.md` (현황판)
3. 현재 다루고 있는 구체적인 `specs/`, `ADR`, `task` 파일

---

## 4. 로컬 전용 개발도구 (`ysdadev`)

저장소의 규칙 준수 상태를 검사하고 하네스 건강을 진단하기 위해 프로젝트 로컬 래퍼 명령을 사용합니다:

* **Windows PowerShell:** `.\ysdadev.cmd check`
* **macOS / Linux / WSL:** `./ysdadev check`

명령 목록은 `.\ysdadev.cmd list`에서 execution registry 기준으로 확인할 수 있으며, 문제 조사 시 `.\ysdadev.cmd diagnose`로 prompt-ready 진단 번들을 만들 수 있습니다.

자세한 명령어와 사용법은 [.ysda-harness/devtool.md](.ysda-harness/devtool.md) 가이드를 참고하세요.

---

## 5. 시작 가이드

* [Quickstart 가이드](doc/quickstart.md) — 신규 또는 기존 프로젝트에 적용하는 빠른 실행 흐름.
* [프로젝트 시작 방법론](doc/project-start-method.md) — 에이전트와 의사소통할 때 지켜야 할 철학.
* [저장소 구조 가이드](doc/repository-structure.md) — 상세 폴더 예시와 README의 역할.
* [오픈소스 전환 체크리스트](doc/public-release-checklist.md) — 비공개 저장소를 공개 저장소로 전환할 때 주의할 점.
* [단축 프롬프트 묶음](prompts/README.md) — 즉시 사용 가능한 복사용 프롬프트 모음.
