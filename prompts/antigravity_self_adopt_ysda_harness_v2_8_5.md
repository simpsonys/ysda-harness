Prompt: Self-Adopt YSDA Harness v2.8.5 + Clean Repository Structure

Context:
- Local repo: D:\Project\ysda-harness
- This repo is the canonical source for YSDA Harness standards.
- The repo currently contains many old versioned template files and zip copies.
- The owner wants the active tree simplified. Historical detail should live in Git history + ADRs + a readable evolution history, not as many active versioned files.
- Remote push is forbidden. Local commits are allowed for this cleanup.

Use the attached/provided v2.8.5 standards as the current source:
- standards/ysda-harness-common.md
- standards/ysda-project-init-harness-standard.md
- standards/ysda-existing-project-harness-adoption-standard.md

Goal:
Self-apply YSDA Harness v2.8.5 to this `ysda-harness` repo and reorganize it into a clean canonical harness repository.

Required decisions already approved by owner:
1. Use Common + mode adapters, not duplicated init/adoption standards.
2. Use project-local `ysdadev`; global/portfolio `ysdadev` is retired.
3. Do not use flat bundle by default.
4. For target projects, use `.ysda-harness/harness-common.md` + `.ysda-harness/harness-mode.md`.
5. The agent creates/updates `harness-version.json`; owner should not write it manually.
6. Keep current active standards only; rely on Git commits/history and ADRs for old versions.
7. For this canonical repo, self-host by referencing `standards/` from `.ysda-harness/harness-version.json`; do not duplicate standards into `.ysda-harness/`.

Work plan:
1. Inspect repo state:
   - Run `git status --short`.
   - List current top-level structure.
   - If there are valuable uncommitted historical files, create a local baseline commit first with message:
     `chore: snapshot current harness workspace before v2.8.5 cleanup`
   - Do not push.

2. Reorganize active files:
   - Create/keep:
     - `standards/ysda-harness-common.md`
     - `standards/ysda-project-init-harness-standard.md`
     - `standards/ysda-existing-project-harness-adoption-standard.md`
   - Remove active old versioned templates/zips after extracting useful history.
   - Do not keep `templates/harness_v284/dist` or flat bundles in active tree.
   - If `templates/` becomes empty or only historical, remove it from active tree.

3. Self-apply harness runtime structure:
   - Create/update `AGENTS.md`.
   - Create/update:
     - `workflow/STATUS.md`
     - `workflow/ROLES.md`
     - `workflow/IO-CONTRACT.md`
     - `workflow/artifact-registry.md`
     - `workflow/traceability-matrix.md`
     - `quality/quality-bar.md`
     - `reports/progress.md`
     - `reports/qna-log.md`
   - Create/update `.ysda-harness/`:
     - `harness-version.json`
     - `invocation-prompts.md`
     - `devtool.json`
     - `devtool.md`
   - For this canonical repo, `harness-version.json` must reference `standards/` directly instead of copying standards into `.ysda-harness/`.

4. Create ADRs for the decisions that happened during the harness evolution:
   - `arch/adr-001-common-core-and-mode-adapters.md`
   - `arch/adr-002-project-local-ysdadev-facade.md`
   - `arch/adr-003-two-file-snapshot-no-default-flat-bundle.md`
   - `arch/adr-004-ci-artifact-retention-and-rolling-release.md`
   - `arch/adr-005-git-history-over-versioned-file-hoarding.md`
   - `arch/adr-006-self-apply-harness-to-canonical-repo.md`
   Use the attached ADR drafts if available, but adapt them to the current repository.

5. Create readable history:
   - Create/update `docs/harness-evolution-history.md`.
   - Summarize v2.6 → v2.8.5.
   - Do not keep all old template files merely for history.

6. Create minimal owner-facing `ysdadev` for this repo:
   - Root wrapper: `ysdadev.cmd`
   - Optional POSIX wrapper: `ysdadev`
   - Implementation: `scripts/ysdadev.py`
   - Commands should be small and real:
     - `info`
     - `list`
     - `doctor`
     - `check`
   - `check` should verify required files exist, version file is parseable JSON, and no active historical template clutter remains.
   - No global ysdadev.

7. Update README and prompts:
   - README should point to current `standards/` files and quick owner prompts.
   - `prompts/README.md` should describe short prompts only.
   - Add/update:
     - `prompts/init-ysda-harness.md`
     - `prompts/adopt-existing-project.md`
     - `prompts/upgrade-ysda-harness.md`
     - `prompts/organize-ysda-harness-repo.md`

8. Validate:
   - Run `.\ysdadev.cmd list`.
   - Run `.\ysdadev.cmd doctor`.
   - Run `.\ysdadev.cmd check`.
   - Run `git status --short`.
   - If ysdadev itself was created/changed, syntax-validate Python.

9. Commit:
   - If not already committed, commit the cleanup with:
     `chore: self-apply YSDA Harness v2.8.5`
   - Do not push.

Output format:
- 수정한 파일
- 제거/정리한 파일
- 현재 상태
- 검증 결과
- 생성한 ADR
- 다음 액션

Constraints:
- Do not push.
- Do not create flat bundle/dist by default.
- Do not keep old versioned templates in the active tree unless there is a specific, documented reason.
- Do not rewrite harness rules into every runtime document. Runtime documents should reference the standards.
- Korean owner summary, compact.
