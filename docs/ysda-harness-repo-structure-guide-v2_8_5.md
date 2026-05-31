# YSDA Harness Repository Structure Guide v2.8.5

## Recommended active structure

```text
D:\Project\ysda-harness\
  README.md
  AGENTS.md

  standards/
    ysda-harness-common.md
    ysda-project-init-harness-standard.md
    ysda-existing-project-harness-adoption-standard.md

  docs/
    quickstart.md
    project-start-method.md
    repository-structure.md
    public-release-checklist.md
    harness-evolution-history.md

  prompts/
    README.md
    init-ysda-harness.md
    adopt-existing-project.md
    upgrade-ysda-harness.md
    organize-ysda-harness-repo.md

  examples/
    ysda-kakao-capture-init-example.md

  arch/
    adr-001-common-core-and-mode-adapters.md
    adr-002-project-local-ysdadev-facade.md
    adr-003-two-file-snapshot-no-default-flat-bundle.md
    adr-004-ci-artifact-retention-and-rolling-release.md
    adr-005-git-history-over-versioned-file-hoarding.md
    adr-006-self-apply-harness-to-canonical-repo.md

  workflow/
    STATUS.md
    ROLES.md
    IO-CONTRACT.md
    artifact-registry.md
    traceability-matrix.md

  quality/
    quality-bar.md

  reports/
    progress.md
    qna-log.md

  .ysda-harness/
    harness-version.json
    invocation-prompts.md
    devtool.json
    devtool.md
    local/ tmp/ run/ cache/   # ignored

  scripts/
    ysdadev.py

  ysdadev.cmd
  ysdadev
```

## What to remove from the active tree

Do not keep versioned historical templates as active files:

```text
templates/project_init_harness_standard_v1_3.md
templates/project_init_harness_standard_v1_4.md
templates/project_init_harness_standard_v2_4.md
templates/ysda_project_init_harness_standard_v2_6.md
templates/ysda_project_init_harness_standard_v2_7.md
templates/harness_v284/
templates/*.zip
```

Before deleting uncommitted files, extract useful rationale into:

```text
docs/harness-evolution-history.md
arch/adr-*.md
reports/progress.md
```

Then rely on Git history for exact previous content.

## Canonical naming rule

Active standards should use stable versionless names:

```text
standards/ysda-harness-common.md
standards/ysda-project-init-harness-standard.md
standards/ysda-existing-project-harness-adoption-standard.md
```

The version belongs in:

```text
standards/* content header
.ysda-harness/harness-version.json
docs/harness-evolution-history.md
git commits/tags
```

not in active filenames.

## Self-hosting rule

Because this repository owns the standards, it does not need to duplicate standards into:

```text
.ysda-harness/harness-common.md
.ysda-harness/harness-mode.md
```

Instead, `.ysda-harness/harness-version.json` can point directly to `standards/`.
