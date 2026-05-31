# YSDA Harness Evolution History

This is a readable summary of major harness direction changes. Detailed historical file content should live in Git history, not as active duplicate templates.

## v2.6 — lifecycle foundation

- Established the core lifecycle: runtime context, roles/IO contract, spec/ADR/task rules, quality bar, traceability, test/evaluation gate, compact output, git/external-data safety, provider routing, and initial DevTool vocabulary.
- Key idea: AI work must leave reviewable traces, not just code.

## v2.7 — execution-friction tuning

- Added Fast MVP exception for low-blast-radius personal projects.
- Clarified that user-visible milestones should remain large while tasks stay rollbackable.
- Reduced concept/Q&A capture noise.
- Rejected a default portfolio-level DevTool orchestrator; preferred project-local adapters.

## v2.8.2 — Common/mode split

- Extracted shared rules into Common Core.
- Init and existing-project adoption became lifecycle-specific mode adapters.
- Goal: prevent drift between two mostly duplicated standards.

## v2.8.3 — project-local ysdadev and global command retirement

- Formalized project-local `ysdadev` as owner-facing façade.
- Retired global/portfolio-level `ysdadev` because it shadowed project-local wrappers.
- Official command on Windows is `.\ysdadev.cmd <command>`.

## v2.8.4 — CI/CD artifact retention and release asset policy

- Added project-neutral CI/CD build artifact retention rules.
- Treated Actions artifacts as temporary diagnostics and release assets as the stable owner/download surface.
- Generalized Android `build release` / `install release` into profile/variant semantics.

## v2.8.5 — simplified operations and self-hosting

- Removed default flat bundle generation from the normal operating model.
- Project snapshots now use two files: `harness-common.md` + `harness-mode.md`.
- Agent creates/updates `harness-version.json`; owner should not maintain it manually.
- Canonical harness repo keeps current active standards only; version history is Git commits + ADRs.
