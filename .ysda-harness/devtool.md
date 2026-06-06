# YSDA DevTool Façade (`ysdadev`) Guide v2.8.9

This document describes how to execute the project-local `ysdadev` CLI commands.

## Official Invocations

All commands must be executed using the project-local wrapper from the repository root:

- **Windows PowerShell:** `.\ysdadev.cmd <command>`
- **macOS / Linux / WSL:** `./ysdadev <command>`

## Commands List

| Command | Gated? | Purpose |
|---|---|---|
| `info` | No | Show project harness metadata and configuration details. |
| `list` | No | List all configured ysdadev facade commands and their gating status. |
| `doctor` | No | Run environmental diagnostics to check pre-requisites (Python, Git). |
| `check` | No | Verify harness file completeness and clean workspace templates. |
| `diagnose` | No | Create a prompt-ready read-only diagnostic bundle. |
| `log collect` | No | Collect configured repo-local logs into an ignored transient bundle. |
| `log stream` | No | Start live reproduction logging to a transient bundle. |
| `log summarize <bundle>` | No | Generate a redacted summary and fix-request prompt from a bundle. |

`ysdadev list` is rendered from the execution registry in `scripts/ysdadev.py`.

- `ysdadev list` shows supported canonical commands by default.
- `ysdadev list --all` shows all supported, unsupported, deferred, and not_applicable commands with reasons.
- `ysdadev list --json` exposes the capability registry for drift tests and tools.

Diagnostic and stream bundles are written under `.ysda-harness/run/diagnostics/<YYYYMMDD-HHMMSS>/`, which is ignored by Git. Raw logs are transient and must not be committed.
