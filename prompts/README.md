# YSDA 하네스 단축 프롬프트 안내서 (Reusable Prompts Guide)

본 디렉터리는 YSDA 하네스 수명 주기별로 소유자(Owner)가 AI 코딩 에이전트와 작업을 시작할 때 복사하여 사용할 수 있는 **목적별 단축 프롬프트 묶음**을 제공합니다. 

각 프롬프트는 `standards/`에 선언된 공통 표준 규칙을 자동으로 인지하여 작동하도록 세심하게 설계되었습니다.

## 1. 프롬프트 바로가기 링크

* **[init-ysda-harness.md](init-ysda-harness.md):** 신규 프로젝트 초기화(Greenfield Init) 시 사용합니다.
* **[adopt-existing-project.md](adopt-existing-project.md):** 이미 개발된 기존 프로젝트에 하네스를 도입(Adoption)할 때 사용합니다. (Lite, Strict/Audit, Monorepo Scoped 모드 제공)
* **[upgrade-ysda-harness.md](upgrade-ysda-harness.md):** 기존 프로젝트에 도입된 하네스를 최신 canonical 표준 버전으로 안전하게 판올림(Upgrade)할 때 사용합니다.
* **[organize-ysda-harness-repo.md](organize-ysda-harness-repo.md):** 하네스 표준 저장소 자체를 청소하고 적용할 때 사용합니다 (본 프로젝트 적용 시 사용한 프롬프트).

---

## 2. 대표 프롬프트 복사용 요약

### 신규 프로젝트 초기화 프롬프트 요약
```text
이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘.
다운로드 가능한 산출물이 있는 프로젝트면 CI/CD artifact retention 정책도 필요한 최소 수준으로 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```

### 기존 프로젝트 하네스 도입 프롬프트 요약
```text
이 기존 프로젝트를 현재 YSDA Harness 기준으로 점검하고 필요한 부분만 보강해줘.
제품 코드 변경 없이 workflow, .ysda-harness, .gitignore, owner-facing ysdadev façade, 필요한 경우 CI/CD artifact retention 정책을 프로젝트 성격에 맞게 준비해줘.
결과는 한국어로 compact하게 요약해줘.
```

상세한 각 프롬프트 파일들의 구조와 선택 가능한 세부 옵션(예: Audit 모드 등)은 링크된 개별 마크다운 파일을 확인하시기 바랍니다.
