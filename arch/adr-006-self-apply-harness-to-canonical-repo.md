# ADR-006 — Self-Apply YSDA Harness to the Canonical Harness Repo

Status: Accepted
Date: 2026-05-31

## Decision brief

Recommended: Apply the existing-project adoption mode to the `ysda-harness` repository itself, with a self-hosting exception.

Why: The harness repo is now a real maintained project and should follow its own visibility, status, ADR, and ysdadev rules.

Owner action: No action required unless the owner wants to revise the harness direction.

## Context

Although the harness was not initialized from the start, it now has enough history and operational decisions that self-adoption preserves context and reduces future drift.

## Decision drivers

- Keep the harness reusable across projects and AI services.
- Reduce repeated owner prompting and command memorization.
- Avoid drift between similar standards.
- Preserve important rationale without keeping noisy historical files forever.
- Keep daily runtime context small.

## Options considered

| Option | Consistency | Duplication | Effort | Result |
|---|---:|---:|---:|---|
| Do not self-apply | Low | Low | Low | Rejected |
| Full normal adoption with copied standards | High | High | Medium | Rejected |
| Self-hosted adoption referencing `standards/` | High | Low | Medium | Accepted |

## Decision

Create normal runtime artifacts (`AGENTS.md`, `workflow/STATUS.md`, ADRs, quality bar, progress/qna logs) while allowing `.ysda-harness/harness-version.json` to reference canonical files in `standards/` instead of duplicating them.

## Consequences

- The harness repo becomes a model example of its own rules.
- Standards are not duplicated into `.ysda-harness/`.
- Future changes can be tracked through STATUS/progress/ADR.

## Follow-up

- Keep remote push owner-gated. Local commits are allowed for this cleanup if the owner requested it.
