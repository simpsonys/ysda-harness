# YSDAHarness

YSDAHarness is a lightweight project-start harness for AI-assisted development.

The goal is simple:

> Do not just build with AI. Build with traceable decisions, visible status, and testable outcomes.

This repository contains reusable Markdown templates and prompts for starting projects with AI coding agents such as Codex, Claude Code, Cursor, Gemini CLI, and Antigravity.

## Current recommendation

Start this repository as **private**.

Make it public only after removing project-specific paths, personal notes, private workflow assumptions, and any real data examples. The harness is reusable, but early versions may contain personal operating style and project history.

## What this harness does

It helps a project start with:

- `AGENTS.md` runtime rules
- `workflow/STATUS.md` Korean owner dashboard
- `spec/` feature specifications
- `arch/` ADRs and final architecture
- `quality/quality-bar.md` lightweight quality requirements
- `qa/` test plan, test cases, sample inputs, manual checklist
- `reports/` progress and evaluation records
- low-noise AI responses
- goal-first implementation flow

## Start here

- [Quickstart](docs/quickstart.md)
- [Project start method](docs/project-start-method.md)
- [Repository structure](docs/repository-structure.md)
- [Public release checklist](docs/public-release-checklist.md)
- [Reusable prompts](prompts/README.md)
- [Current harness standard](standards/ysda-project-init-harness-standard.md)

## Minimal project init prompt

```text
Local: <project-local-path>
Git: <git-remote-or-none>
Purpose: <project-purpose>

Harness: <path-to>/standards/ysda-project-init-harness-standard.md

첨부 또는 지정한 Init Harness 기준으로 harness만 초기화해줘.
제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

## Recommended modes

| Mode | Use case | Required artifacts |
|---|---|---|
| Lite | toy, experiment, short script | `AGENTS.md`, `workflow/STATUS.md`, `tasks/`, simple checklist |
| Standard | real personal app or reusable tool | Lite + `spec/`, core ADRs, `arch/final-architecture.md`, `quality/quality-bar.md`, `qa/test-cases` |
| Full | course assignment, patent, company design, public framework | Standard + traceability, ROLES, IO-CONTRACT, architecture evaluation |

Default to **Lite** or **Standard**. Do not use Full unless the project really needs it.

## Runtime rule

The full Init/Adoption Harness is a bootstrap/reference document. Normal AI work should not reload the full harness.

Normal work should read only:

1. `AGENTS.md`
2. `workflow/STATUS.md`
3. active `spec/`, `ADR`, `task`, and `qa` files directly relevant to the task

## DevTool Façade (`ysdadev`)

To check the repository compliance and status, use the project-local devtool wrapper:
- Windows: `.\ysdadev.cmd check`
- macOS/Linux: `./ysdadev check`

## Core principle

A harness is successful only if it makes development clearer and faster after the first setup. If the harness becomes larger than the product, reduce the mode.

