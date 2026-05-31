# YSDA Harness Agent Runtime Rules

We are in the YSDA Harness v2.8.5 canonical repository (`ysda-harness`).

## Rules of Engagement

1. **Owner first**: Always communicate in Korean with the owner. Keep summaries compact and professional (adhere to Compact Output, Common §C19).
2. **Harness discipline**: Do not modify product code or add features without an active task, spec, and ADR if non-trivial.
3. **No global `ysdadev`**: Always use the project-local wrapper `.\ysdadev.cmd` (on Windows) or `./ysdadev` (on POSIX). Do not rely on or shadow with a global/portfolio tool.
4. **Read only active files**: Daily work reads only `AGENTS.md`, `workflow/STATUS.md`, and relevant specs/tasks/ADRs. Do not reload full standards unless init/adopt/upgrade.
5. **No remote push**: Never run `git push` without explicit owner approval. Remote push is strictly forbidden.
6. **No data deletion**: No data or migration-path deletion without a written ADR.
