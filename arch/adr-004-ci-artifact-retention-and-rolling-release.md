# ADR-004 — CI Artifact Retention + Rolling Latest Release Policy

Status: Accepted
Date: 2026-05-31

## Decision brief

Recommended: Treat CI artifacts as temporary diagnostics and release assets as the stable owner download surface.

Why: Projects that produce APKs/installers/static bundles can exhaust CI artifact storage or lose useful builds if retention is unmanaged.

Owner action: No action required unless the owner wants to revise the harness direction.

## Context

YSDA Notify Capture needed GitHub Actions APK builds with short artifact retention and a rolling latest release so the newest APK remains available without accumulating long-lived CI artifacts.

## Decision drivers

- Keep the harness reusable across projects and AI services.
- Reduce repeated owner prompting and command memorization.
- Avoid drift between similar standards.
- Preserve important rationale without keeping noisy historical files forever.
- Keep daily runtime context small.

## Options considered

| Option | Storage pressure | Latest build availability | Complexity | Result |
|---|---:|---:|---:|---|
| Long-lived Actions artifacts | High | Medium | Low | Rejected |
| Short artifacts only | Low | Low | Low | Insufficient |
| Short artifacts + rolling latest release | Low | High | Medium | Accepted |

## Decision

Harness Common includes a project-neutral CI/CD artifact retention rule. Android APKs are an example, not the only target. Signing/secrets/deploy remain owner-gated.

## Consequences

- Personal/internal tools can keep latest build available without growing artifact storage.
- Public releases still need versioned tags and release notes.
- Unsigned release artifacts must not be called install-pass.

## Follow-up

- Add CI/CD only after local `ysdadev build` works, unless CI is the explicit validation goal.
