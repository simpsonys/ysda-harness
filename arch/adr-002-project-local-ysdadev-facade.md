# ADR-002 — Project-Local `ysdadev` Façade, No Global Orchestrator

Status: Accepted
Date: 2026-05-31

## Decision brief

Recommended: Use project-local `ysdadev` wrappers and retire global/portfolio-level `ysdadev`.

Why: The owner wants one command vocabulary without memorizing Gradle/NPM/Python/ADB commands, but a global tool caused command shadowing.

Owner action: No action required unless the owner wants to revise the harness direction.

## Context

In `ysda-kakao-capture`, bare `ysdadev list` invoked the old global portfolio command, while `./ysdadev.cmd list` invoked the intended project-local façade. That ambiguity is unsafe.

## Decision drivers

- Keep the harness reusable across projects and AI services.
- Reduce repeated owner prompting and command memorization.
- Avoid drift between similar standards.
- Preserve important rationale without keeping noisy historical files forever.
- Keep daily runtime context small.

## Options considered

| Option | Owner friction | Collision risk | Maintainability | Result |
|---|---:|---:|---:|---|
| Global `ysdadev` orchestrator | Low | High | Medium/High | Rejected |
| Per-project unrelated scripts | High | Low | Low | Rejected |
| Project-local wrapper with common vocabulary | Low | Low | Medium | Accepted |

## Decision

Each project owns `ysdadev.cmd`, optional `ysdadev`, `scripts/ysdadev.py`, and `.ysda-harness/devtool.json`. Official Windows invocation is `./ysdadev.cmd <command>` or `.\ysdadev.cmd <command>` in PowerShell.

## Consequences

- No global command is required.
- The owner gets a consistent vocabulary: `build`, `test`, `install`, `run`, `doctor`.
- Agents must only use commands declared by the project.

## Follow-up

- Keep any future portfolio dashboard under a different name or make it a non-shadowing delegator.
