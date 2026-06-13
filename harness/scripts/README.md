# harness/scripts

This harness is **Markdown / Obsidian-first** and intentionally ships with **no executable scripts** by default.

Per `AGENTS.md`, agents must not generate CLI/Batch/Shell/Python automation unless the user explicitly asks. Processing is performed by an AI agent following the contracts and prompts in this repo — not by code.

If you later add optional helper scripts (e.g. a bundle-scaffolding helper), keep them:

- Optional — the workflow must still work without them.
- Personal-data-free — read paths from `vault_config.local.yaml`, never hard-code a vault path.
- Documented here and referenced from the relevant workflow.
