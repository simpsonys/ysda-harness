# Repository Structure

Recommended structure for a project using YSDAHarness.

```text
project-root/
  AGENTS.md
  README.md
  workflow/
    STATUS.md
    artifact-registry.md
    ROLES.md
    IO-CONTRACT.md
    traceability-matrix.md
  spec/
    spec-001-<title>.md
  arch/
    adr-001-<title>.md
    final-architecture.md
  quality/
    quality-bar.md
  qa/
    test-plan-001-<title>.md
    test-cases-001-<title>.md
    manual-test-checklist.md
    sample-inputs.md
  tasks/
    task-001-<title>.md
  reports/
    progress.md
    eval/
      eval-001-<title>.md
  ops/
    debugging-guide.md
  release/
    release-checklist.md
  doc/
    glossary.md
    context.md
    observations.md
```

## `doc/` vs `docs/`

Use `doc/` by default for project notes, concept notes, glossary, observations, and research notes.

Do not create both `doc/` and `docs/` unless there is a clear reason.

Use `docs/` only when the repository has a hosted documentation site or a static docs generator.

## README role

`README.md` is a map, not a dump.

It should link to:

- [current status](../workflow/STATUS.md)
- `arch/final-architecture.md`
- `quality/quality-bar.md`
- `spec/`
- `arch/` ADRs
- `qa/`
- `tasks/`
- `doc/`
- `ops/debugging-guide.md`
- `release/release-checklist.md`

Do not paste every design detail into README.
