# 권장 저장소 구조 (Repository Structure)

YSDA Harness를 적용한 프로젝트의 모범 구조를 제안합니다.

```text
project-root/
  AGENTS.md                 # AI 작동 규칙 규칙
  README.md                 # 프로젝트 통합 안내 지도
  workflow/
    STATUS.md               # 실시간 프로젝트 대시보드
    artifact-registry.md    # 산출물 대장
    ROLES.md                # 역할 권한 경계
    IO-CONTRACT.md          # 산출물 흐름 계약
    traceability-matrix.md  # 추적성 격자 표
  spec/
    spec-001-<title>.md     # 기능 명세서
  arch/
    adr-001-<title>.md     # 아키텍처 결정 레코드 (ADR)
    final-architecture.md   # 최종 시스템 아키텍처 정의서
  quality/
    quality-bar.md          # 5대 최소 품질 기준
  qa/
    test-plan-001-<title>.md # 테스트 계획서
    test-cases-001-<title>.md# 상세 테스트 케이스
    manual-test-checklist.md# 수동 검증 체크리스트
    sample-inputs.md        # 검증용 테스트 데이터 명세
  tasks/
    task-001-<title>.md     # 작업 및 롤백 단위 태스크
  reports/
    progress.md             # 진행 히스토리 저널
    eval/
      eval-001-<title>.md   # 최종 구현 평가 보고서
  ops/
    debugging-guide.md      # 긴급 상황 디버깅 가이드
  release/
    release-checklist.md    # 배포용 최종 체크리스트
  doc/
    glossary.md             # 전문 용어 사전
    context.md              # 비즈니스 도메인 맥락 정보
    observations.md         # 분석 관찰 기록
```

---

## 1. `doc/` 와 `docs/` 디렉터리의 구분

* **`doc/` 디렉터리 (기본값):**
  프로젝트 내부 기록, 개념 정의서, 용어 사전, 단순 관찰 일지 및 온프레미스 분석 정보를 저장하는 기본 경로입니다.
  두 폴더를 동시에 생성하지 말고 프로젝트 내부용 기록은 일관되게 `doc/`를 사용합니다.
* **`docs/` 디렉터리:**
  웹상에 호스팅되는 정적 웹사이트(GitHub Pages 등)를 배포하거나, Sphinx/Docusaurus 같은 정적 문서 생성 도구를 사용할 때에만 한정적으로 만듭니다.

---

## 2. README 파일의 명확한 가이드 역할

`README.md`는 정보를 무분별하게 쏟아놓는 쓰레기통이 아니라, 전체 저장소 지도를 명확하게 보여주는 **종합 안내 지도**여야 합니다.

README 내부에는 정보를 직접 길게 나열하는 대신 다음 핵심 문서들을 깔끔하게 링크로 연결해야 합니다:
* [실시간 현황 대시보드](../workflow/STATUS.md)
* `arch/final-architecture.md` (아키텍처 요약)
* `quality/quality-bar.md` (품질 기준선)
* 기능 명세 및 ADR 결정 내역 링크
* QA 계획 및 개발 진척 사항 링크
* 디버깅 가이드 및 릴리즈 체크리스트 링크

모든 시스템 설계 세부 사항을 README에 덮어놓고 붙여넣지 마십시오. 세부 설계는 개별 문서로 분리해야 에이전트의 가독성과 토큰 효율이 크게 향상됩니다.
