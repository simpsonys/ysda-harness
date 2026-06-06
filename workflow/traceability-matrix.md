# YSDA 하네스 요구사항 추적성 매트릭스 (Traceability Matrix)

Common §C14 가이드라인에 따라 모든 핵심 요구사항 및 아키텍처 의사결정이 누락되지 않고 완벽하게 검증(Test)되었는지를 단 한 눈에 투명하게 관리합니다.

| 요구사항 / 아키텍처 마일스톤 | 명세서 (Spec) | 결정서 (ADR) | 품질 기준 (Quality Bar) | 테스트 케이스 (Test Case) | 상태 (Status) |
|---|---|---|---|---|---|
| **Core/어댑터 분리** | 해당 없음 (단순화) | [ADR-001](../arch/adr-001-common-core-and-mode-adapters.md) | Simplicity (간결성) | 해당 없음 | Passed |
| **프로젝트 로컬 래퍼 구축** | 해당 없음 (단순화) | [ADR-002](../arch/adr-002-project-local-ysdadev-facade.md) | Reproducibility (재현성) | 로컬 `doctor`/`check` 실행 검증 | Passed |
| **2파일 로컬 스냅샷 포맷** | 해당 없음 (단순화) | [ADR-003](../arch/adr-003-two-file-snapshot-no-default-flat-bundle.md) | Maintainability (유지보수성) | 해당 없음 | Passed |
| **CI 산출물 임시 보존** | 해당 없음 (단순화) | [ADR-004](../arch/adr-004-ci-artifact-retention-and-rolling-release.md) | Simplicity (간결성) | 해당 없음 | Passed |
| **저장소 클러터 백업 제거** | 해당 없음 (단순화) | [ADR-005](../arch/adr-005-git-history-over-versioned-file-hoarding.md) | Maintainability (유지보수성) | `ysdadev check` 클러터 탐지 | Passed |
| **본 레포 자체 하네스 적용** | 해당 없음 (단순화) | [ADR-006](../arch/adr-006-self-apply-harness-to-canonical-repo.md) | Simplicity (간결성) | `ysdadev check` 구성 요소 체크 | Passed |
| **ysdadev diagnostics/list registry** | [Spec-001](../specs/spec-001-v2.8.8-diagnostics-list-registry.md) | [ADR-009](../arch/adr-009-v2.8.8-diagnostics-list-registry.md) | Reproducibility / Maintainability | `tests/test_ysdadev.py`, `ysdadev diagnose` | Passed |
| **런타임 종료 절차 / Artifact Closure Gate** | 해당 없음 (런타임 규칙) | [ADR-007](../arch/adr-007-v2.8.6-runtime-closure-workflow.md) | Maintainability (유지보수성) | `ysdadev check` 미러 마커/closure 점검 | Passed |
| **무결성·일관성 강화 (depth 분리/미러 마커)** | 해당 없음 (정합성) | [ADR-008](../arch/adr-008-v2.8.7-integrity-consistency-pass.md) | Maintainability (유지보수성) | `ysdadev check` adoption_depth/mirror 점검 | Passed |
| **Artifact Lifecycle / capability registry / log stream** | 해당 없음 (ADR-010 Verification Plan) | [ADR-010](../arch/adr-010-v2.8.9-artifact-registry-streaming.md) | Observability / Maintainability | `tests/test_ysdadev.py`, `ysdadev check`(release 일관성), `ysdadev log stream` | Passed |
