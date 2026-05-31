# YSDA Harness Traceability Matrix

Every important requirement has a design decision and a test, preventing developer drift (Common §C14).

| Feature / Goal | Spec | ADR | Quality Bar | Test Case | Status |
|---|---|---|---|---|---|
| Core/Adapter Split | None (Trivial) | [ADR-001](../arch/adr-001-common-core-and-mode-adapters.md) | Simplicity | None | Passed |
| Local Façade | None (Trivial) | [ADR-002](../arch/adr-002-project-local-ysdadev-facade.md) | Reproducibility | Local doctor/check | Passed |
| Two-File Snapshot | None (Trivial) | [ADR-003](../arch/adr-003-two-file-snapshot-no-default-flat-bundle.md) | Maintainability | None | Passed |
| CI Retention Rules | None (Trivial) | [ADR-004](../arch/adr-004-ci-artifact-retention-and-rolling-release.md) | Simplicity | None | Passed |
| Clean Repository | None (Trivial) | [ADR-005](../arch/adr-005-git-history-over-versioned-file-hoarding.md) | Maintainability | `ysdadev check` template | Passed |
| Self-Adoption | None (Trivial) | [ADR-006](../arch/adr-006-self-apply-harness-to-canonical-repo.md) | Simplicity | `ysdadev check` files | Passed |
