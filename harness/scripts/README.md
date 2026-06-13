# harness/scripts

This Work Harness is **Markdown / Obsidian-first** and ships with **no executable scripts** by default.

Processing is performed by an AI agent following the contracts and prompts in this repo — not by code. Per `AGENTS.md`, agents must not generate CLI/Batch/Shell/Python automation unless the user explicitly asks.

If you ever add optional helpers, keep them: optional, confidentiality-aware, reading paths from `vault_config.local.yaml` (never hard-coded), and documented here.
