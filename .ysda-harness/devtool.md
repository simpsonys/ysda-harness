# YSDA DevTool Façade (`ysdadev`) Guide

This document describes how to execute the project-local `ysdadev` CLI commands.

## Official Invocations

All commands must be executed using the project-local wrapper from the repository root:

- **Windows PowerShell:** `.\ysdadev.cmd <command>`
- **macOS / Linux / WSL:** `./ysdadev <command>`

## Commands List

| Command | Gated? | Purpose |
|---|---|---|
| `info` | No | Show harness metadata (version, applied mode, applied date). |
| `list` | No | List all configured commands in `devtool.json`. |
| `doctor` | No | Check environment pre-requisites (Python 3.x, Git CLI). |
| `check` | No | Verify repository files and ensure no obsolete template clutter remains. |
