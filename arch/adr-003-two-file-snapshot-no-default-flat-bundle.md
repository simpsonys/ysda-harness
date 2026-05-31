# ADR-003 — Two-File Project Snapshot Instead of Default Flat Bundle

Status: Accepted
Date: 2026-05-31

## Decision brief

Recommended: Use `.ysda-harness/harness-common.md` + `.ysda-harness/harness-mode.md`; do not generate flat bundles by default.

Why: Flat bundles reduce AI attachment risk, but they add another generation step and contradict the goal of lowering maintenance overhead.

Owner action: No action required unless the owner wants to revise the harness direction.

## Context

The owner explicitly prefers short instructions and minimal operational steps. Requiring a dist/flat generation pipeline before every project application is too much for the current maturity level.

## Decision drivers

- Keep the harness reusable across projects and AI services.
- Reduce repeated owner prompting and command memorization.
- Avoid drift between similar standards.
- Preserve important rationale without keeping noisy historical files forever.
- Keep daily runtime context small.

## Options considered

| Option | Simplicity | AI context safety | Maintenance | Result |
|---|---:|---:|---:|---|
| Flat bundle default | Medium | High | Medium/High | Rejected for now |
| Common + mode files | High | Medium/High | Low | Accepted |
| Single monolithic standard | Medium | High | Medium | Rejected due to mode bloat |

## Decision

Canonical repo maintains three active standards. Each target project receives two snapshots: `harness-common.md` and `harness-mode.md`. `harness-version.json` is created by the agent.

## Consequences

- No build/dist step is required.
- The agent must read two files during init/adopt/upgrade.
- Flat bundle remains optional for a specific AI service that repeatedly misses context.

## Follow-up

- Revisit flat bundle only if repeated attachment/context failures occur.
