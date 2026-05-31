# ADR-005 — Git History Over Historical Template File Hoarding

Status: Accepted
Date: 2026-05-31

## Decision brief

Recommended: Keep only current active harness standards in the working tree; rely on Git history and ADRs for previous versions.

Why: The canonical harness repo accumulated many old template files and zip bundles, making it harder to know what the current source of truth is.

Owner action: No action required unless the owner wants to revise the harness direction.

## Context

The owner wants version evolution preserved, but not by keeping many files that nobody will read. Git is the right version history mechanism.

## Decision drivers

- Keep the harness reusable across projects and AI services.
- Reduce repeated owner prompting and command memorization.
- Avoid drift between similar standards.
- Preserve important rationale without keeping noisy historical files forever.
- Keep daily runtime context small.

## Options considered

| Option | Active tree clarity | Historical recovery | Maintenance | Result |
|---|---:|---:|---:|---|
| Keep every old file | Low | High | High | Rejected |
| Delete all history | High | Low | Low | Rejected |
| Current files + Git history + ADR/history summary | High | High enough | Low | Accepted |

## Decision

Active standards use versionless names under `standards/`. Version bumps are committed. Important rationale is captured in ADRs and `docs/harness-evolution-history.md`.

## Consequences

- The repo becomes much easier to navigate.
- Previous versions remain recoverable through Git.
- Major design choices remain readable without opening old templates.

## Follow-up

- Before deleting uncommitted historical files, create a baseline commit or extract their useful decisions into history/ADR documents.
