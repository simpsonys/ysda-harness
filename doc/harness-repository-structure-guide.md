# 저장소 활성 구조 가이드 (Harness Repository Structure Guide)

> 버전리스 문서입니다. 구체적 규격 버전은 `.ysda-harness/harness-version.json`과 각 표준 헤더에 명시됩니다 (현재 v2.8.9).

## 1. 권장 활성 작업 트리 구조

본 `ysda-harness` 표준 저장소는 불필요한 백업 카피를 남기지 않고 다음과 같이 정돈된 구조를 유지합니다:

```text
D:\Project\ysda-harness\
  README.md                 # 프로젝트 한글 설명 및 통합 안내 지도
  AGENTS.md                 # 에이전트 런타임 수칙 (영어 전용)

  standards/                # 표준 명세서 디렉터리 (영어 유지)
    ysda-harness-common.md
    ysda-project-init-harness-standard.md
    ysda-existing-project-harness-adoption-standard.md

  doc/                      # 소유자용 한국어 가이드 문서
    quickstart.md
    project-start-method.md
    repository-structure.md
    public-release-checklist.md
    harness-evolution-history.md

  prompts/                  # 한국어 단축 프롬프트 묶음
    README.md
    init-ysda-harness.md
    adopt-existing-project.md
    upgrade-ysda-harness.md
    organize-ysda-harness-repo.md

  examples/                 # 구체적인 예시 문서
    ysda-kakao-capture-init-example.md

  arch/                     # 아키텍처 결정 레코드 (ADR)
    adr-001-common-core-and-mode-adapters.md
    adr-002-project-local-ysdadev-facade.md
    adr-003-two-file-snapshot-no-default-flat-bundle.md
    adr-004-ci-artifact-retention-and-rolling-release.md
    adr-005-git-history-over-versioned-file-hoarding.md
    adr-006-self-apply-harness-to-canonical-repo.md
    adr-007-v2.8.6-runtime-closure-workflow.md
    adr-008-v2.8.7-integrity-consistency-pass.md
    adr-009-v2.8.8-diagnostics-list-registry.md
    adr-010-v2.8.9-artifact-registry-streaming.md

  specs/
    spec-001-v2.8.8-diagnostics-list-registry.md

  workflow/                 # 실시간 진척 상황
    STATUS.md               # 실시간 프로젝트 대시보드
    ROLES.md                # 협업 역할 정의서
    IO-CONTRACT.md          # 산출물 승인 계약서
    artifact-registry.md    # 산출물 대장
    traceability-matrix.md  # 추적성 매트릭스 표

  quality/
    quality-bar.md          # 5대 최소 품질 기준

  reports/
    progress.md             # 진척 상황 기록 로그
    qna-log.md              # 결정 사항 질의응답 로그

  tasks/
    task-001-v2.8.6-update.md
    task-002-v2.8.7-update.md
    task-003-v2.8.8-diagnostics-list-registry.md
    task-004-v2.8.9-standards-and-facade-update.md

  tests/
    test_ysdadev.py         # registry/list/diagnostics drift 테스트

  .ysda-harness/            # 하네스 버전 및 도구 매핑 메타데이터
    harness-version.json
    invocation-prompts.md
    devtool.json
    devtool.md

  scripts/
    ysdadev.py              # registry-backed 로컬 devtool python 스크립트

  ysdadev.cmd               # Windows PowerShell 래퍼
  ysdadev                   # POSIX 래퍼
```

---

## 2. 작업 트리에서 완전히 제거된 파일 목록

버전 히스토리 백업 목적으로 활성 작업 공간을 어지럽히던 구버전 파일들은 전부 로컬 Git 커밋 기록으로 보존되고 **활성 트리에서 완전히 삭제**되었습니다:
* `templates/project_init_harness_standard_v1_3.md` ~ `v2_4.md`
* `templates/ysda_project_init_harness_standard_v2_6.md` ~ `v2_8_2.md`
* `templates/harness_v284/` 하위 전체 및 zip 복사본
* `prompts/ysda_notify_capture_harness_v2_8_apply_prompt.md`

이들의 역사적 핵심 의결 사항은 `doc/harness-evolution-history.md` 및 `arch/adr-005-git-history-over-versioned-file-hoarding.md`에 정리되어 보존됩니다.

---

## 3. 표준 명명 및 자체 호스팅 규칙

* **버전리스(Versionless) 명명법:**
  활성 표준 파일은 항상 파일명에 버전을 붙이지 않고 고정된 명칭(`ysda-harness-common.md` 등)을 유지하여 링크가 깨지는 현상을 방지합니다. 구체적 규격 버전은 파일 내용 헤더 및 `.ysda-harness/harness-version.json`에 명시합니다.
* **자체 호스팅(Self-Hosting):**
  본 저장소 자체가 표준 규격의 생산지이므로, `.ysda-harness/` 내부에 별도의 스냅샷 파일(`harness-common.md` 등)을 복사하여 중복 보관하지 않습니다. 대신 `harness-version.json` 메타데이터가 `standards/` 디렉터리의 원본 파일을 다이렉트로 가리키도록 자체 호스팅 설정을 적용합니다.
