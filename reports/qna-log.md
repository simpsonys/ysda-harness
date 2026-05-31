# YSDA Harness Q&A Log

Persisted log of repository-relevant design decisions and clarifications.

## Session Log (2026-05-31)

### Q1: Should the canonical repository copy standard files to `.ysda-harness/`?
- **Answer**: No. According to Common §C30, the canonical repository itself owns the standards, so `.ysda-harness/harness-version.json` should point directly to the files in `standards/` rather than creating redundant copies inside `.ysda-harness/`.
- **References**: Common §C30 (Canonical Repository Maintenance), [ADR-006](../arch/adr-006-self-apply-harness-to-canonical-repo.md).

### Q2: What is the official command facade on Windows?
- **Answer**: On Windows, the official explicit command is `.\ysdadev.cmd <command>`. Bare `ysdadev` is only for owner shell aliases. Global/portfolio `ysdadev` is completely retired to prevent shadowing local project commands.
- **References**: Common §C25, [ADR-002](../arch/adr-002-project-local-ysdadev-facade.md).

### Q3: How do we handle historical versioned templates?
- **Answer**: We stage all active old versioned templates (e.g. `templates/project_init_harness_standard_v1_3.md`, etc.) and commit them as a local baseline snapshot commit first (`chore: snapshot harness workspace before v2.8.5 cleanup`), and then delete them. Their design rationale is preserved in ADRs and `docs/harness-evolution-history.md`, while the exact previous content can always be recovered using Git history.
- **References**: Common §C3, §C30, [ADR-005](../arch/adr-005-git-history-over-versioned-file-hoarding.md).
