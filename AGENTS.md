# YSDA Harness Agent Runtime Rules

We are in the YSDA Harness v2.8.9 canonical repository (`ysda-harness`).

## Rules of Engagement

1. **Owner first**: Always communicate in Korean with the owner. Keep summaries compact and professional (adhere to Compact Output, Common §C19).
2. **Harness discipline**: Do not modify product code or add features without an active task, spec, and ADR if non-trivial.
3. **No global `ysdadev`**: Always use the project-local wrapper `.\ysdadev.cmd` (on Windows) or `./ysdadev` (on POSIX). Do not rely on or shadow with a global/portfolio tool.
4. **Read only active files**: Daily work reads only `AGENTS.md`, `workflow/STATUS.md`, and relevant specs/tasks/ADRs. Do not reload full standards unless init/adopt/upgrade.
5. **No remote push**: Never run `git push` without explicit owner approval. Remote push is strictly forbidden.
6. **No data deletion**: No data or migration-path deletion without a written ADR.

<!-- ysda-runtime-mirror: Common v2.8.9 (C31/C9/C20/C19) -->
## Runtime Work Cycle

Daily prompts are intentionally short. For normal work, follow this cycle:

1. Read `workflow/STATUS.md` and the active spec/ADR/task before editing.
2. Identify the active unit: task / ADR / checkpoint / bugfix / trivial change.
3. If the work is non-trivial and no task exists, create a task first.
4. Implement only the active unit; do not silently expand scope. **Do not create generic durable implementation plan files (e.g., `implementation_plan.md`, `plan.md`).**
5. Validate using declared `ysdadev` or documented project commands only.
6. Before commit, close artifacts (Artifact Closure Gate):
   - update task DoD/status,
   - update ADR status (e.g., Proposed → Accepted) if implemented,
   - update `workflow/STATUS.md`,
   - update progress/eval/registry/traceability when applicable,
   - inspect staged files.
7. Commit only when code, docs, task, and STATUS agree.
8. Never push without explicit owner approval.
9. Report compactly: changed files / validation / task/ADR closure / commit hash / push status / next action.
