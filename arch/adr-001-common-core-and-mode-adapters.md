# ADR-001 — Common Core + Mode Adapter Split

Status: Accepted
Date: 2026-05-31

## Decision brief

Recommended: Use one common rules document plus thin init/adoption mode adapters.

Why: Shared rules had begun to duplicate across init and existing-project adoption; separating them prevents drift.

Owner action: No action required unless the owner wants to revise the harness direction.

## Context

Init and adoption standards both need Compact Output, ADR format, quality-bar, external-data gates, Code Assist routing, and ysdadev rules. Keeping two full copies made every future improvement error-prone.

## Decision drivers

- Keep the harness reusable across projects and AI services.
- Reduce repeated owner prompting and command memorization.
- Avoid drift between similar standards.
- Preserve important rationale without keeping noisy historical files forever.
- Keep daily runtime context small.

## Options considered

| Option | Drift risk | AI usability | Maintenance | Result |
|---|---:|---:|---:|---|
| One giant standard | Low | Medium | Medium | Too broad for mode-specific work |
| Two duplicated standards | High | High | Low initially | Rejected due to drift |
| Common + mode adapters | Low | High | Medium | Accepted |

## Decision

Maintain `standards/ysda-harness-common.md` as the only source of shared rules. Keep init/adoption files limited to lifecycle-specific behavior.

## Consequences

- Future shared-rule changes happen in one place.
- Mode files stay short and easier to review.
- Agent prompts can still be short because mode files reference Common sections.

## Follow-up

- When a new lifecycle appears, add another mode adapter rather than copying Common.
