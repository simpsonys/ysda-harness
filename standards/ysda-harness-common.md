# YSDA Harness Common Core v2.8.9

> Single source of the reusable, project-neutral, provider-neutral rules shared by both YSDA harness
> standards (Init and Existing-Project Adoption). Those standards reference sections here as `Common §Cn`
> and add only their lifecycle-specific content. Edit shared rules here, never in the standards.
> Bootstrap/reference document — not loaded during normal project work (see §C4).

---

## C0. Purpose & core principle

Make AI-assisted projects understandable, reviewable, resumable.

> Do not just build with AI. Build a system where AI work leaves understandable traces — so the owner is
> never forced to choose architecture or implementation options without a readable artifact first.

Standardizing terminology, structure, and workflow makes projects consistent across a portfolio and shareable.

## C1. Project-neutrality

No hardcoded project/product/repo/platform/framework/domain. Use placeholders (`<project-name>`, `<core-feature>`),
conditional examples, reusable categories (external input, private data, sync, export, release). The only
branded constant is the harness's own `ysdadev` tool name and `.ysda-harness/` home.

## C2. Documentation namespace & folder budget

Default doc namespace is `doc/` (not `docs/`; `docs/` only for a hosted site). Recommended top-level:

```text
AGENTS.md  README.md
workflow/   # STATUS, NEXT, ROLES, IO-CONTRACT, artifact-registry, traceability
spec/  arch/  quality/  qa/  tasks/  reports/  doc/  ops/  release/
scripts/         # project-local devtool adapter + helper scripts
.ysda-harness/   # harness snapshot, version, invocation prompts, devtool contract
.agents/         # provider-native skills/workflows
```

Optional: `model/`, `docs/`, `maintenance/`. Avoid other top-level folders unless listed, platform-required,
owner-requested, or separating clearly different artifact types. If both `doc/` and `docs/` exist, pick one
(prefer `doc/`) and migrate gradually.

## C3. `.ysda-harness/` home + snapshot discipline

Canonical source is split for maintainability and **does not keep every historical version as active files**:

```text
standards/
  ysda-harness-common.md
  ysda-project-init-harness-standard.md
  ysda-existing-project-harness-adoption-standard.md
```

Version history is carried by Git commits/tags and `doc/harness-evolution-history.md` (an internal doc, so `doc/`
per §C2; a canonical repo that publishes a hosted site may mirror it under `docs/`), not by accumulating
`*_v1_*`, `*_v2_*`, and zip copies in the active tree. Historical files may be deleted from the working tree
after their useful decisions are captured in ADRs/history and the state is preserved by Git.

Project-local home uses a **two-file frozen snapshot** by default:

```text
.ysda-harness/
  harness-common.md      # frozen copy of canonical Common at adoption/init time
  harness-mode.md        # frozen copy of selected mode adapter: init or existing-adoption
  harness-version.json   # created/updated by the agent: version, mode, source files, checksums/date
  invocation-prompts.md  # short owner prompts for this project/mode
  devtool.json
  devtool.md
  local/ tmp/ run/ cache/ # ignored transient files
```

The owner should not manually maintain `harness-version.json`. During init/adopt/upgrade, the agent must create
or update it. A minimal valid shape:

```json
{
  "harness_version": "2.8.9",
  "applied_mode": "init | adopt | audit | scoped | upgrade | self-hosted",
  "adoption_depth": "lite | standard | full | null",
  "applied_date": "YYYY-MM-DD",
  "canonical_root": "<git url or local sync path>",
  "common_file": ".ysda-harness/harness-common.md",
  "mode_file": ".ysda-harness/harness-mode.md",
  "source_common": "standards/ysda-harness-common.md",
  "source_mode": "standards/<selected-mode-standard>.md",
  "common_checksum": "<sha256>",
  "mode_checksum": "<sha256>",
  "agents_md_mirror_version": "2.8.9",
  "notes": [
    "Project-local snapshot. Update through harness init/adopt/upgrade, not manual edits.",
    "Official Windows command is .\ysdadev.cmd <command>."
  ]
}
```

Field semantics:

- `applied_mode` is the **lifecycle operation** the agent performed: `init` (greenfield, Init standard),
  `adopt`/`audit`/`scoped` (Existing-Project standard), `upgrade` (re-sync an existing harness to a newer
  canonical), `self-hosted` (the canonical `ysda-harness` repo applying itself per §C30).
- `adoption_depth` records the Existing-Project **depth mode** (§E3) when `applied_mode` is `adopt`: `lite`,
  `standard`, or `full`. For `audit`/`scoped` the depth equals the mode and `adoption_depth` is `null`. For
  `init`/`upgrade`/`self-hosted` it is `null`. This keeps the two axes (operation vs depth) from colliding.
- `agents_md_mirror_version` records which canonical Common version was last mirrored into `AGENTS.md` (§C4,
  §C31). When it lags `harness_version`, the runtime Work Cycle / Closure Gate text in `AGENTS.md` is stale and
  must be re-mirrored. The agent stamps this on every init/adopt/upgrade. See §C4 mirror-marker rule.
- **Scoped sidecar (§E10):** in an unowned/handoff bundle, redact or omit `canonical_root`, `source_common`,
  and `source_mode` if they would leak internal infrastructure paths (Common §C20).

Discipline:

1. **Single canonical source set.** Shared rules are edited only in Common. Init/adoption hold lifecycle-specific
   rules only.
2. **Two-file project snapshot.** Project-local snapshots are frozen copies. If local edits are needed, record
   them as project-specific docs/ADRs, not as changes to the copied standard.
3. **Checksums make drift visible.** Checksums are optional for tiny experiments but recommended for maintained
   projects.
4. **Daily work does not read the standards** (§C4). Standards are read only at init/adopt/upgrade or explicit
   owner request.
5. **No default flat bundle.** A flat bundle (`Common + mode in one file`) is optional only when a specific AI
   service repeatedly misses multi-file context. Do not introduce a dist/build step by default.

Canonical harness repository exception: the repository that owns these standards may use `standards/` itself as
the source/snapshot and keep only `.ysda-harness/harness-version.json`, `invocation-prompts.md`, and devtool
metadata under `.ysda-harness/`. See §C30.

## C4. Bootstrap vs Runtime

The full standard is a bootstrap reference, not a per-task input — this is what keeps daily token/latency low.
During normal work the agent reads only: `AGENTS.md`, `workflow/STATUS.md`, the active spec/ADR/task, and
task-specific skills when needed. Read the full standard only at init/adopt/upgrade or on explicit request.

Runtime-critical workflow must be mirrored into `AGENTS.md`. The standards remain bootstrap/reference documents, but rules required for every coding session — especially the Runtime Work Cycle (§C31), task closure (§C9), git safety (§C20), and compact output (§C19) — must be summarized in `AGENTS.md` during init/adopt/upgrade. Daily prompts stay short because the agent reads `AGENTS.md`, not the full standard.

**Mirror marker (drift detection).** The mirrored runtime block in `AGENTS.md` must open with a version marker
comment, e.g. `<!-- ysda-runtime-mirror: Common v2.8.9 (C31/C9/C20/C19) -->`, and the same version must be
recorded as `agents_md_mirror_version` in `harness-version.json` (§C3). On init/adopt/upgrade the agent compares
this marker against `harness_version`; if they differ, the `AGENTS.md` runtime section is stale and must be
re-mirrored before relying on it. This makes the mirror versioned instead of silently rotting across upgrades.

## C5. User-facing language

Owner-facing output Korean-first; English for filenames, commands, APIs, identifiers, status tokens
(`Proposed`/`Accepted`/`Rejected`/`Blocked`). `workflow/STATUS.md` is a Korean-first dashboard. Compact output
(§C19) does not mean English.

## C6. Roles & I/O contract

`workflow/ROLES.md` + `workflow/IO-CONTRACT.md`. Roles: Owner (always), Planner, Architect, Implementer,
Evaluator/QA, UX Reviewer (UI work only), Documenter. Each has explicit inputs / outputs / must-not-do
(e.g. Architect must not mark an ADR Accepted without owner approval; Implementer must not change architecture
silently). MultiAgent is optional, not default — use multiple roles only when separation improves quality
(architecture trade-off, security/storage risk, UI review, post-impl evaluation, repeated failure after 2 tries).

## C7. Spec rule

`spec/spec-{nnn}-<specific-title>.md`. Short, concrete, reviewable. Avoid broad files. Includes: 목적, 포함/제외
범위, user-visible behavior, acceptance criteria, related ADRs/tests.

## C8. ADR rule

Two-step: `Proposed → owner review → Accepted/Rejected/Superseded → implementation`. Never ask the owner to
choose without a readable `Proposed` ADR first. Format:

```markdown
## Decision brief
Recommended / Why / Owner action
## Decision drivers
- quality bar / 제약 (quality/quality-bar.md)
## 대안 비교
| 대안 | <driver-1> | <driver-2> | 복잡도 | 리스크 | 비고 |
```

Decide by driver-based comparison, not narrative. Alternatives: min 2, max 3 (hybrid/phased detail goes
inside an option). Tables default; Mermaid when clearer. Not an essay.

## C9. Task rule

`tasks/task-{nnn}-<specific-title>.md`. One task = one reviewable/committable/rollbackable unit. Fields: 목적,
연결(spec/ADR/TC), 작업 내용, Definition of Done, Rollback. Three granularities are distinct:

| Axis | Basis | Frequency |
|---|---|---|
| Task decomposition | 추적·실행·복구 단위 | as small as useful |
| User-visible milestone | 사용자가 체감하는 기능/흐름 | large |
| Owner stop (checkpoint) | risk gate only | rare |

Owner stop only for: data-loss risk, schema/migration, external auth, deploy, real-user-data write/apply,
public release, ADR-needing decision, 2 consecutive failures. Otherwise auto-proceed and update STATUS. No
micro-checkpoints.

### Artifact Lifecycle Matrix

| Artifact | Path / Pattern | Create Condition | Update Condition | Closure / Commit Gate | Omit / Archive Condition |
|---|---|---|---|---|---|
| `workflow/STATUS.md` | `workflow/STATUS.md` | Initial bootstrap / adoption | Task/milestone state change, blocker/checkpoint update, owner decision affecting next action, validation failure affecting continuation, release readiness | Freshness pass: reflects current next action, blockers, and checkpoint queue | Never omitted; keep active |
| `reports/progress.md` | `reports/progress.md` | Initial bootstrap / adoption | After every non-trivial session & commit claiming completion | Append session summary, validation command/result, commit hash (if any), next action | Never omitted; keep active |
| `reports/qna-log.md` | `reports/qna-log.md` | Initial bootstrap / adoption | Durable owner decision, rationale, failed attempt cause, trade-off, changed assumption | Append entry for session if durable decision/rationale occurred | Limit to ~5 entries/session; omit trivial commands/syntax or off-project research |
| `workflow/artifact-registry.md` | `workflow/artifact-registry.md` | Initial bootstrap / adoption | New/renamed/superseded/archived/deleted durable artifact | Freshness pass: register new/renamed/superseded durable files | Never omitted; keep active |
| `tasks/task-*` | `tasks/task-{nnn}-*.md` | Non-trivial unit of work | Progress during execution | Mark DoD items; mark deferred with reason + follow-up task | Omit for trivial work (task-only allowed) |
| `arch/adr-*` | `arch/adr-{nnn}-*.md` | Non-trivial architectural decision proposal | Owner review feedback, implementation | If approved, promote Proposed -> Accepted before product implementation | Archive/supersede via ADR-000 or successor ADR |
| `workflow/adr-candidates.md` | `workflow/adr-candidates.md` | Standard/Audit adoption / non-trivial checkpoint | Triggered checkpoints / owner reviews | Update candidate status (keep, promote, resolve, drop) | Omit in Lite mode; backlog title-only if >5 |
| `quality/technical-debt-register.md` | `quality/technical-debt-register.md` | Standard/Audit adoption / discovery | Triggered checkpoints / debt resolution | Update debt status and dated notes; reflect in STATUS | Omit in Lite mode; limit to 10 active items |
| `arch/current-architecture.md` | `arch/current-architecture.md` | Standard/Audit adoption / init | Structural changes during milestone | Sync with baseline architecture and major module changes | Omit in Lite/Scoped mode |
| `arch/final-architecture.md` | `arch/final-architecture.md` | Before non-trivial implementation | Design adjustments | Sync component structural boundaries | Omit for Fast MVP / trivial work |
| `quality/quality-bar.md` | `quality/quality-bar.md` | Initial bootstrap / adoption | Critical quality constraint change | Verify compliance with all 5-7 quality bars | Never omitted; keep active |
| `qa/manual-test-checklist.md` | `qa/manual-test-checklist.md` | Before MVP release / adoption | New manual verification scenarios | Verify commands run successfully | Omit if purely automated |
| `qa/test-plan-*`, `qa/test-cases-*` | `qa/test-plan-{nnn}-*.md`, `qa/test-cases-{nnn}-*.md` | Before non-trivial implementation | New coverage requirements | Verify test definitions are complete | Omit for Fast MVP / trivial work |
| `reports/eval/*` | `reports/eval/eval-{nnn}-*.md` | After non-trivial implementation | Test result updates | Verify execution outputs against spec/TDR | Omit for Fast MVP / trivial work |
| `ops/debugging-guide.md` | `ops/debugging-guide.md` | Before MVP release | New troubleshooting paths | Verify commands and debug logs map correctly | Omit if trivial |
| `release/release-checklist.md` / `ops/release-artifacts.md` | `release/release-checklist.md`, `ops/release-artifacts.md` | Before MVP release / CI adoption | Target releases / triggers | Verify version tags, checksums, and assets | Omit if no public distribution |
| `README.md` | `README.md` | Initial bootstrap / adoption | Commands, architecture, folder, workflow, release changes | Verify navigation maps are up to date | Placeholder allowed at bootstrap |
| `.ysda-harness/devtool.json` | `.ysda-harness/devtool.json` | Façade implementation | Facade commands, profiles, log sources changes | Verify command registry & execution map are in sync | Defer under Fast MVP |
| `.ysda-harness/devtool.md` | `.ysda-harness/devtool.md` | Façade implementation | Facade commands/usage changes | Sync with `devtool.json` registry | Defer under Fast MVP |
| `AGENTS.md` runtime mirror | `AGENTS.md` | Initial bootstrap / adoption | Upgrade / runtime cycle changes | Verify mirror marker matches metadata | Never omitted; keep active |
| `.ysda-harness/harness-version.json` | `.ysda-harness/harness-version.json` | Init / Adopt / Upgrade | Upgrade, mode changes | Verify `harness_version`, `agents_md_mirror_version` match | Never omitted; keep active |

#### Required Semantics
- **STATUS.md**: Update after any task/milestone state change, blocker/checkpoint change, owner decision affecting next action, validation failure that affects continuation, or release/readiness state change.
- **progress.md**: Append after every non-trivial implementation/adoption/upgrade/diagnostic session and every commit that claims completion. Include summary, validation, commit hash if any, and next action.
- **qna-log.md**: Append only when a project-relevant answer/decision/rationale will help future work: owner clarification, owner approval/rejection, architecture rationale, failed attempt cause, changed assumption, trade-off. Do not log trivial command syntax or off-project research. Limit to about 5 entries/session.
- **artifact-registry.md**: Update whenever a durable artifact is created, renamed, superseded, archived, or deleted.
- **ADRs**: If owner approval exists for a Proposed ADR or ADR candidate, update/promote it before product implementation and before any completion commit. Do not leave implemented decisions as `Proposed`.
- **adr-candidates.md / technical-debt-register.md**: When a checkpoint trigger fires, either keep, promote, resolve, or drop with a dated note; reflect the result in STATUS.
- **Devtool docs**: Any change to executable ysdadev commands, profile mapping, gating, diagnostics, or wrapper behavior must update both `devtool.json` and `devtool.md`, or ensure `devtool.md` is generated/checked from the same registry.
- **AGENTS/runtime mirror**: On init/adopt/upgrade, if the mirror marker differs from `harness-version.json`, re-mirror before relying on AGENTS.

#### Documentation impact rule
- For each completion commit, the task/progress entry should say either `Documentation impact: updated <files>` or `Documentation impact: none — <reason>`.
- This is not required for tiny purely mechanical commits unless the commit changes user-visible behavior, commands, architecture, workflow, release, data/privacy behavior, diagnostics, or tests.

### Artifact Closure Gate

Before creating a local commit that claims a task, checkpoint, or milestone is complete, the agent must run a "durable artifact freshness pass" to ensure no linked durable artifacts silently rot:

1. **Task Closure**: Re-open every active `tasks/task-*` file touched or completed. Mark DoD items as checked `[x]`; mark incomplete items as Deferred `[ ]` with reason + follow-up. Record validation command + PASS/FAIL.
2. **ADR Closure**: If the work implemented an approved ADR, ensure the ADR status is updated (e.g., `Proposed` → `Accepted` or `Accepted` → `Superseded`).
3. **Status Sync**: Update `workflow/STATUS.md` to reflect the current state of tasks and milestones (current next action, blockers, and checkpoints).
4. **Progress Logging**: Append progress entry to `reports/progress.md` with session summary, validation command, commit hash, and next action. Include `Documentation impact: updated <files>` or `Documentation impact: none — <reason>` where required.
5. **Q&A Log**: Append to `reports/qna-log.md` if the session included a durable owner decision, rationale, failed attempt cause, or changed assumption.
6. **Registry Sync**: Update `workflow/artifact-registry.md` for new, renamed, superseded, archived, or deleted durable files.
7. **Devtool & Documentation Docs**: Update `devtool.json`, `devtool.md`, README, and release checklists when commands, release, or user-facing behavior changed.
8. **Validation Proof**: Ensure the exact validation command run and PASS/FAIL status are recorded in the task/progress files.
9. **Stage & Inspect**: Stage and inspect changed files before commit. Artifact updates must be included in the commit that claims completion.

A commit must not claim completion while linked artifacts remain inconsistent or have unchecked required DoD items (unless explicitly deferred).

**Mechanical enforcement.** `ysdadev check` runs a release/version consistency gate over this Freshness Pass: it fails if the ADR matching the current `harness_version` is not `Accepted` (catching a version stamp that ran ahead of approval) and if `traceability-matrix.md`, `artifact-registry.md`, `reports/progress.md`, or `doc/harness-evolution-history.md` do not reference the current version. Run it before any completion commit so closure drift is detected automatically rather than by review (ADR-010).

## C10. Concept capture

Owner asks a concept/tech question during work → answer in Korean **and** persist to `doc/{title}.md` (specific
title, one topic/file) + register in `artifact-registry.md`. Format: 핵심(2~4줄) / 프로젝트 관련성 / 선택지·trade-off /
참고. Persist only reusable, project-relevant knowledge. Exclude trivial command/syntax, one-off debugging,
generic AI questions, off-project research (use a separate AI chat).

## C11. Q&A logging

`reports/qna-log.md` append-only. Log project-relevant Q&A/rationale that helps future work (architecture
discussion, clarifications, attempt→failure→cause, owner decisions, open assumptions). Promote concept → doc,
decision → ADR, leave a link. ≤ ~5 entries/session. Format `날짜 / Q / A·결론 / 연결`. Don't pollute STATUS.

## C12. ID allocation

Numbered artifacts (spec/adr/task/QS/TC/eval): scan dir, allocate `max+1`. No reuse, renumber, or gap-filling.
On suspected collision, stop and report. **Multi-agent (§C6):** `max+1` is not race-safe across parallel
sessions, so concurrent agents must serialize ID allocation — reserve the ID by creating the file stub (or a
placeholder entry in `artifact-registry.md`) before doing the work, and on a detected duplicate ID, stop and
report rather than auto-renumber.

## C13. Quality Bar Lite

`quality/quality-bar.md`, 5–7 bars. Categories: Data Safety, Privacy, Testability, Observability,
Recoverability, Simplicity, Maintainability. For personal/financial/health/credential/customer/private raw
data: Data Safety, Privacy, Testability, Observability mandatory.

Measurable reference (non-blocking; only for ADR-driving bars): Data Safety = write 실패 시 원본 무손실 + 복구 경로;
Privacy = 민감 원문 평문 미잔존; Testability = 외부 의존 없이 핵심 로직 테스트 + 핵심 경로 TC; Observability = 실패 원인 식별 가능,
not silent; Recoverability = 직전 상태 복귀 + rollback 문서화; Maintainability = 다음 session이 STATUS+spec/ADR로 재개.

## C14. Traceability Lite

`workflow/traceability-matrix.md` — every important feature has a decision and a test. Keep short.

| Need/Feature | Spec | ADR | Quality Bar | Test Case | Status |

## C15. Trivial / non-trivial + Fast MVP

Non-trivial if any: (a) persistence/schema, (b) external IO/network/API/webhook/file-message intake,
(c) security/privacy/credential, (d) migration/deletion, (e) ≥2 modules/files, (f) hard-to-reverse. Else
trivial — task only, no separate ADR/final-architecture.

**Fast MVP exception:** for low-blast-radius personal MVPs, don't block the first working version on full
architecture/test artifacts. Minimum: `AGENTS.md`, `STATUS.md`, `quality-bar.md`, one short spec/task,
`manual-test-checklist.md`. Require full final-architecture + test-plan + test-cases before: real-data
migration, destructive write/apply, public release, schema change, multi-device sync, irreversible storage,
credential/auth, or any ADR-level decision. Record the exception + later gate trigger in STATUS.

## C16. Test/eval gate + manual docs

Non-trivial work normally has `qa/test-plan-{nnn}-*.md` + `qa/test-cases-{nnn}-*.md` (Fast MVP may defer per
C15). For external-input projects cover: valid, missing-required, malformed, duplicate, persistence, UI/state,
export/delete/archive, privacy boundary. After impl: `reports/eval/eval-{nnn}-*.md`. Before MVP release:
`qa/manual-test-checklist.md` (prefer `ysdadev` commands), `qa/sample-inputs.md`, `ops/debugging-guide.md`,
`release/release-checklist.md`.

## C17. Implementation Readiness Gate

Before product code, verify present: AGENTS, README, STATUS, active spec, accepted ADRs, final-architecture,
quality-bar, test-plan, test-cases, task. Missing → create the missing review artifact first; stop for owner
review if a decision is needed. Exception: Fast MVP (C15) uses the minimum set and records deferred gates.

## C18. Proactive next-artifact

If the next action is a review artifact (spec/ADR/doc/test plan/final architecture/quality bar/status),
create it — don't merely recommend. But keep ADRs `Proposed`; don't implement before approval; don't mark
`Accepted` without owner approval.

## C19. Compact Output Contract

Default for all agents (override only to diagnose a failure). Omit full diffs/file contents/long logs/unchanged
code/restated project docs/intermediate reasoning. Include: one sentence per change (what/why); validation as
command + PASS/FAIL; on failure, failing command + cause + next action; code refs as path+lines. Passing tasks
≤ 30 lines. Shape: `수정한 파일 / 현재 상태 / 다음 액션`. For committed work, include task/ADR closure status: active task file, Done / Partial / Deferred, ADR accepted status, validation command + PASS/FAIL, local commit hash, and push status. Don't repeat compliance checklists; mention non-actions only
when owner asked, a stop gate blocked work, or safety/ambiguity requires it.

## C20. Git & safety + external data gate

- No push without explicit owner approval; on remote mismatch, stop and ask.
- No data/migration-path deletion without an ADR. No private raw data in repo docs (redact).
- **External/real user data is not source:** don't copy into repo/commit; tools take the data path as an
  explicit arg (no auto-discovery); audit read-only; migration dry-run first; apply requires backup + reviewed
  clean dry-run + explicit approval phrase + owner's direct execution; write previews to a separate path;
  read-only approval ≠ apply authorization.

## C21. Security Model (conditional — untrusted input / codegen / AI output / plugins)

Path: `intent → typed plan → validation → dry-run preview → confirmation → execution → transaction log`.
External/NL input never directly mutates; generated output is draft only (never auto-installed/executed/
imported); data-only bundles reject executables; plugins enforce declared permissions but loaded code stays
untrusted; secrets from env not repo; don't send local files/trees/secrets by default; AI providers optional,
disabled by default.

## C22. Release separation + Documentation impact (conditional — public distribution)

Two repos: private source (code/tests/prompts/AIHistory/internal docs/full history) vs public release
(artifacts/curated docs/release notes/checksums). Never publish internal detail, prompts/AIHistory, internal
branches, secrets. Public files via allowlist; fine-grained public-scoped tokens, never committed. On
user-facing change, update docs or record `Documentation impact: none` + reason in the commit body.

## C23. README rule

Entry point, not boilerplate. Create/substantially update at implementation readiness (placeholder allowed at
bootstrap / Fast MVP). Content: name + one-line purpose; STATUS link; MVP scope + non-goals; quick
build/run/test commands; `ysdadev` guide link when configured; final-architecture link; documentation map
(relative links); repo structure; data/privacy notes; workflow + harness note; release notes. README is a map,
not a duplicate. Update on readiness, major architecture change, command change, release/workflow change,
folder change — not every tiny change.

## C24. Provider adapters + Code Assist routing

`AGENTS.md` is the runtime rule file (Codex reads it directly). Thin adapters only: `CLAUDE.md`, `GEMINI.md`,
`.cursor/rules/*`, `.agents/skills/*`, `.agents/workflows/*` — point to AGENTS/STATUS, don't duplicate. Route
model/mode by risk: include Mode (local/server), Assistant (Codex: version + reasoning level), Plan-Mode-first
for schema/migration/sync/auth/external-data/broad-refactor/rollback-sensitive, and when-to-switch. Broad
analysis = analysis model read-only; routine impl = coding model medium; risk-adjacent = high reasoning + Plan
Mode first.

## C25. DevTool contract (`ysdadev`)

Mandatory = the **contract** (`.ysda-harness/devtool.json` map + `devtool.md` guide + the `ysdadev` vocabulary and safety below). Recommended default impl = a Python CLI adapter (`scripts/ysdadev.py`) + thin root wrappers:

```text
ysdadev.cmd     # Windows PowerShell / cmd
ysdadev         # macOS / Linux / WSL
```

A stack where Python is a burden may use a stack-native adapter; the contract is unchanged. **Façade First, Legacy Second:** `ysdadev` is the project-local harness façade and must not be a pass-through alias that simply invokes legacy tool help. Legacy tools (e.g. `DevToolFora.ps1`, Gradle scripts, npm scripts, Makefiles) are handlers/mappings behind the façade, never the user-facing command surface. `./ysdadev list` and `./ysdadev.cmd list` must show the canonical ysdadev registry, not legacy tool usage text. If a legacy command maps cleanly, wire it as a handler. If a canonical command is applicable but missing, implement the smallest safe handler or mark it `deferred` with a reason. If a canonical command is not applicable, mark it `not_applicable` with a reason. Do not silently omit commands from the capability model.

**Deferral (Fast MVP, C15):** defer the façade until ≥2–3 commands are worth wrapping or just after the first working version; doc/research/design-only projects may limit to `info`/`list`/`doctor` or omit.

Official invocation is project-local and explicit:

```text
Windows PowerShell: .\ysdadev.cmd <command>
cmd.exe:             ysdadev.cmd <command>
macOS/Linux/WSL:     ./ysdadev <command>
```

Bare `ysdadev <command>` is optional owner convenience only. It may be provided by the owner's shell profile function/alias that delegates to the current directory's wrapper. A global/portfolio-level `ysdadev` command must not shadow project-local wrappers. The harness standard assumes the legacy global/portfolio `ysdadev` has been retired.

Principles: standardize the contract, not one global orchestrator. Primary user = owner, not autonomous agent — agents must not invent commands (only those in `devtool.json` / project-local `ysdadev list` are valid) and must not run owner-gated commands without explicit owner intent in the current task. Prefer the official explicit project-local form (`.\ysdadev.cmd ...` / `./ysdadev ...`).

### Command capability registry + `list` drift rule

`ysdadev list` must be generated from the same command registry / `devtool.json` used for execution. Do not maintain a separate hardcoded help text that can drift.

Minimum registry discipline:
1. `devtool.json` must contain a full capability registry of the canonical harness command vocabulary.
2. Each command/capability entry must declare:
   - `canonical_name`: canonical name string.
   - `summary`: concise description.
   - `status`: capability state: `supported` (executable handler configured), `unsupported` (not implemented yet), `deferred` (delayed, with reason), `not_applicable` (not relevant to this project type, with reason), or `alias` (pointing to another canonical verb).
   - `gating`: `agent-safe` or `owner-gated`.
   - `handler` / `mapping`: executable legacy command, script path, or target action.
   - `platform_constraints` / `profile_constraints`: e.g. "all", "windows", "macos", "debug", "release".
   - `list_visible`: Boolean flag determining default visibility in help.
   - `reason`: string explaining why status is `unsupported`, `deferred`, or `not_applicable`.
3. `ysdadev list` renders `supported` (and visible) canonical commands by default.
4. `ysdadev list --all` renders supported + deferred + unsupported + not_applicable capabilities with status and reason.
5. `ysdadev list --json` exposes the entire capability registry for automated tests and tools.
6. `devtool.md` is either generated from the registry or tested against it.
7. A devtool change is incomplete unless tests prove:
   - the local wrapper invokes the harness adapter, not legacy help directly;
   - every supported visible command appears in `ysdadev list`;
   - `ysdadev list --all` accounts for every canonical vocabulary command;
   - every documented command exists in the registry;
   - every supported command has a handler/mapping and correct gating.

Vocabulary + gating:

| Command | Meaning | Gated? |
|---|---|---|
| `info` / `list` / `doctor` | metadata / available commands / prereq check | agent-safe |
| `diagnose` | run declared read-only diagnostics and create a prompt-ready diagnostic bundle | agent-safe unless configured to include device/OS/private logs |
| `log collect` | collect configured repo/build/test/runtime logs into an ignored transient bundle | conditional; owner-gated for device/OS/external/private logs |
| `log stream` / `log stream <source>` | start live reproduction logging (e.g. `device`, `app`, `runtime`) to a transient bundle | conditional; owner-gated unless explicitly declared as safe redacted source |
| `log summarize <bundle>` | create a redacted concise summary and fix-request prompt from a diagnostic/log/stream bundle | agent-safe |
| `build` / `build <profile>` | build artifact/profile/variant | agent-safe |
| `test unit` / `test smoke` / `test localhost` | tests / local web smoke | agent-safe |
| `clean` | remove build/cache only (no source/data) | agent-safe |
| `device list` / `device doctor` | list connected devices / check connectivity | agent-safe |
| `device connect <target>` | connect to a specific device/emulator | owner-gated |
| `package status <pkg>` | check if package is installed / version | agent-safe |
| `package uninstall <pkg>` | remove package from device (destructive) | owner-gated |
| `install` / `install <profile>` | install local artifact/profile to device/runtime | owner-gated |
| `install clean <profile>` | uninstall existing package then install (destructive) | owner-gated |
| `test device` | device/instrumented checks | owner-gated |
| `run` / `run <profile>` | launch app/process/profile | owner-gated |
| `release prepare` / `release verify` | local release readiness checks; no upload/push | owner-gated unless read-only |

### Diagnostics and log bundles

Problem investigation should be reproducible without pasting scattered terminal output into chat. A project may expose `diagnose`, `log collect`, `log stream`, and `log summarize` when it has meaningful logs or failure artifacts.

Default behavior:

```text
.ysda-harness/run/diagnostics/<YYYYMMDD-HHMMSS>/
  manifest.json              # commands, timestamps, exit codes, tool versions
  command-output/            # captured stdout/stderr from declared diagnostics
  logs/                      # configured log files or command outputs
  diagnostic-summary.md      # redacted concise summary
  fix-request-prompt.md      # copyable prompt for the next AI/code-assist session
```

Rules:
1. Bundles are transient and ignored by Git. Raw logs must not be committed. If a durable lesson is needed, summarize it in `reports/progress.md`, `reports/qna-log.md`, or `reports/eval/*` with sensitive content redacted.
2. `diagnose` should prefer read-only commands: `info`, `doctor`, version checks, recent failed command output, `git status --short`, and project-specific safe log locations.
3. **Live reproduction logging (`log stream`):** For transient, short-buffered, or device/app-specific issues, `log stream` is preferred.
   - Flow: **Start streaming first → user reproduces the issue → Ctrl+C stops capture → finalize bundle → summarize → create fix-request prompt.**
   - During streaming:
     - Print the transient bundle path immediately.
     - Write metadata to `manifest.json` (start time, command, source, filters, env/tool versions).
     - Capture stream output to bounded log files under `logs/`.
     - Tee concise status updates to the console without flooding/spamming the output.
     - Ctrl+C must terminate child processes gracefully, record end time, size statistics, exit reasons, and display the next suggested command (e.g. `log summarize`).
     - Generate or update `diagnostic-summary.md` and `fix-request-prompt.md` after stream termination.
     - If summarization fails, retain raw logs/manifest and report the partial failure clearly.
4. Device logs (`adb logcat`, simulator logs), OS logs, user-data paths, network traces, and app-private raw data are privacy-sensitive. They require owner intent in the current task unless the project explicitly declares a safe, redacted, repo-local source.
5. Redaction is mandatory before generating `diagnostic-summary.md` or `fix-request-prompt.md`. Default redaction covers tokens, passwords, authorization headers, private keys, API keys, cookies, e-mail-like identifiers, and home-directory/private path fragments.
6. Output is bounded. Default to recent logs / tail windows / size caps (max bytes, max duration limits where supported). A failed command should show the failing command, exit code, cause hint, and bundle path — not dump the full log to the terminal.
7. If a command in the diagnostic pipeline fails, record it in `manifest.json` and continue where safe.
8. `log collect` and `log stream` must never auto-discover arbitrary user files. All log sources must be explicitly declared in `devtool.json`.

push/deploy/migration/real-data: always owner-gated, `requires_owner_execution: true` in `devtool.json`.
`test localhost` manages full lifecycle (check → start server → wait URL → smoke → PASS/FAIL → shutdown unless `--keep`); never a hanging `npm run dev`. `devtool.json` is a declarative committed map; transient outputs go to ignored `.ysda-harness/{local,tmp,run,cache}/`. If a configured command fails, fail clearly. Output follows C19.

## C26. Phase Runner (optional)

Bounded auto-sprint via `workflow/NEXT.md` (current phase + after-success target + "run current only").
Runner: read AGENTS/STATUS/NEXT + active artifacts; execute exactly one phase; advance the marker only on
green; on real failure don't advance and record failure + next action; never chain; never execute the advanced
phase in the same run; on parse failure stop. Ceiling: "one phase, advance only on green, never chain."

## C27. Final architecture

Before implementation (non-trivial, outside Fast MVP), accepted ADRs integrate into
`arch/final-architecture.md`: runtime structure, components, data flow, accepted-ADR summary, implementation
boundaries, explicit non-goals, test hooks, Mermaid when useful.

## C28. Short invocation discipline

Daily prompts are short; detailed behavior lives in the standards/common. Each standard defines its owner
prompts once in its own appendix and mirrors them to `.ysda-harness/invocation-prompts.md` at bootstrap. Do not
duplicate prompt text across sections.


## C29. CI/CD and build artifact retention (conditional — projects that produce distributable artifacts)

Apply when the project produces APKs, installers, wheels, archives, static-site bundles, model files, or other
downloadable build outputs. This rule is project-neutral; Android APKs are one concrete example.

Principle: CI artifacts are temporary diagnostics; release assets are the stable owner/download surface. Do not
let every run accumulate long-lived large artifacts by default.

Default policy:

1. **CI first, release later.** Add CI only after local `ysdadev build` / relevant tests work, or when the owner
   explicitly wants CI as the validation gate.
2. **Short CI artifact retention.** Upload workflow artifacts only when useful for debugging or handoff, and set
   a short `retention-days` value appropriate to the project (personal default: 3–7 days). Do not rely on
   Actions artifacts as long-term storage.
3. **Rolling latest release for owner binaries.** For personal/internal tools where the owner mainly needs the
   newest build, use a rolling release such as `latest`/`nightly`/`dev-latest`: update or replace assets so only
   the current downloadable build is kept. This avoids artifact-storage pressure while keeping the latest build
   available.
4. **Tagged releases for real distribution.** For public/customer/user-facing releases, use versioned tags and
   release notes; do not overwrite historical release assets unless the project explicitly defines a rolling
   channel.
5. **No secrets by default.** CI release publishing must use repository-provided tokens/permissions or explicit
   secrets. Signing keys, keystores, certificates, API keys, and deploy tokens are never committed. Signing and
   public deployment are owner-gated decisions.
6. **Least permissions.** Workflow permissions should be scoped to the needed actions only, for example read
   contents for CI and write contents only when updating releases.
7. **Document the artifact contract.** README/release docs must say where to get the latest build, what is
   temporary, what is permanent, and whether artifacts are debug/unsigned/signed/release-ready.
8. **Wire `ysdadev` to lifecycle profiles.** If CI builds `debug` and `release`, mirror locally where practical:
   `ysdadev build`, `ysdadev build release`, `ysdadev install`, `ysdadev install release` only when each command
   has a real, verified mapping. Unsupported profiles fail clearly.
9. **Retention is a design decision.** If artifacts are large, private, sensitive, legally relevant, or expensive
   to rebuild, record the retention/release policy in an ADR or release checklist. Otherwise document it in
   `release/release-checklist.md` or `ops/release-artifacts.md`.

Validation checklist:

```text
local:   ysdadev list / doctor / build / relevant profile builds
CI:      workflow syntax valid; trigger intentional; cache safe; artifact paths correct
release: rolling asset update verified or intentionally deferred; docs updated
safety:  no secrets committed; push/release owner-approved; retention not excessive
```

---

## C30. Canonical harness repository maintenance (conditional — the `ysda-harness` repo itself)

Apply only to the repository that owns the harness standards.

Principles:

1. **Self-host, but do not duplicate.** The canonical repo may point `.ysda-harness/harness-version.json` directly
   at `standards/ysda-harness-common.md` and the selected mode file instead of copying them again into
   `.ysda-harness/`.
2. **Current files stay versionless.** Active standards use stable names:
   `ysda-harness-common.md`, `ysda-project-init-harness-standard.md`,
   `ysda-existing-project-harness-adoption-standard.md`. Do not keep every old version as active templates.
3. **History lives in Git.** Version changes are captured by commits and optionally tags. Do not retain
   `v1_3`, `v2_4`, `v2_8_4.zip`, or similar historical copies unless there is a specific research/archive reason.
4. **Decision history lives in ADRs.** Preserve important design decisions as ADRs, not by keeping many template
   files. At minimum, capture decisions about Common/mode split, project-local `ysdadev`, two-file snapshot vs
   flat bundle, CI artifact retention, and git-history-over-file-hoarding.
5. **Clean active tree.** A good canonical repo has a small active structure: `standards/`, `docs/` (or `doc/`),
   `prompts/`, `examples/`, `workflow/`, `arch/`, `quality/`, `reports/`, `.ysda-harness/`, and optional
   `scripts/` + project-local `ysdadev`.
6. **Local commits are allowed; push is gated.** The agent may make local commits when the owner explicitly asks
   to organize/version the harness repo. Remote push remains owner-gated (C21).

Suggested local commit flow:

```text
1. If there are valuable uncommitted historical files, create a baseline/local-snapshot commit first.
2. Reorganize to the current minimal structure.
3. Commit: chore: self-apply YSDA Harness v2.8.5
4. Commit later changes as normal version increments, e.g. chore: update harness standard to v2.8.6
```

## C31. Runtime Work Cycle

This is the default per-session workflow for implementation or maintenance work. It must be mirrored into `AGENTS.md` during init/adopt/upgrade so daily prompts can remain short.

### 1. Load runtime context

Read only the runtime source of truth unless the owner explicitly asks for a harness upgrade:

```text
AGENTS.md
workflow/STATUS.md
active spec / ADR / task
project-local devtool guide when commands are needed
```

Do not read the full harness standards during normal work unless this is init/adopt/upgrade or an explicit owner request.

### 2. Identify the active unit

Before editing product code, identify the active unit:

```text
Task / ADR / checkpoint / bugfix / trivial change
```

If no task exists and the work is non-trivial, create a task first. For trivial work, update STATUS/progress after completion.

### 3. Make the smallest coherent change

Implement the active unit only. Do not silently expand scope. If a new architecture/deployment/privacy/rollback decision appears, stop product-code changes and create/update ADR candidate or Proposed ADR.

### 4. Validate with declared commands

Use only commands declared in the project-local devtool contract or documented project scripts. Do not invent command names. Record the exact command and PASS/FAIL.

### 5. Close artifacts before commit

Before any commit that claims a task/checkpoint/milestone is complete, run the **Artifact Closure Gate (§C9)** —
that gate is the single source for closure steps (Task → ADR → Status → Traceability → Stage & Inspect). Do not
maintain a separate closure checklist here; follow §C9 so the two never drift.

Task and ADR closure must happen before commit, not after commit/amend.

### 6. Commit locally only when coherent

A commit may be created only when code + docs + task/status agree. No remote push without explicit owner approval.

### 7. Report compactly

Final report follows §C19:

```text
수정한 파일 / 검증 / task closure status / commit hash / push 여부 / 다음 액션
```

Do not paste full diffs, logs, or long restatements unless needed to diagnose a failure.

---

## Changelog

```text
v2.8.9 — artifact lifecycle matrix, ysdadev capability registry/list contract, `log stream` live diagnostics.
  C9: defined explicit Artifact Lifecycle Matrix defining create/update/closure/omit conditions for harness docs.
  C9: added a "Documentation impact" rule for completion commits.
  C9/C31: strengthened the Artifact Closure Gate to require a "durable artifact freshness pass" before completion commits.
  C25: added `log stream` and `log stream <source>` commands for live reproduction logging.
  C25: defined the project façade contract where ysdadev is the façade, and legacy tools are hidden handlers.
  C25: updated devtool.json command registry schema to support capability models (canonical name, status, reason, etc.) and `ysdadev list --all`.

v2.8.8 — added ysdadev diagnostics/log collection and command-list drift prevention.
  C25: added command registry discipline so `ysdadev list` is generated from the same registry/devtool map used for execution.
  C25: added `diagnose`, `log collect`, and `log summarize` vocabulary with privacy-aware gating and ignored transient bundles.
  C25: defined diagnostic bundle shape and prompt-ready `fix-request-prompt.md` output for failure handoff.
  synced Init/Adoption version references to v2.8.8.

v2.8.7 — consistency / traceability / maintainability pass (cross-file integrity fixes).
  C3: added `agents_md_mirror_version` + `adoption_depth` to version.json; documented applied_mode semantics and the `self-hosted` (§C30) operation; required Scoped redaction of canonical_root/source paths.
  C4: added the AGENTS.md runtime mirror version-marker rule so mirror drift across upgrades is detectable.
  C9/C31: removed the duplicate closure checklist — C31 step 5 now references the single §C9 Artifact Closure Gate (added explicit ADR closure to the runtime path).
  C12: added multi-agent ID-reservation rule (max+1 is not race-safe).
  C2/C3: fixed doc/ vs docs/ — harness-evolution-history.md lives under `doc/` (docs/ is hosted-site only).
  synced Init (I2/I5) and Existing-Project (E2/E3/E9/E10/E11/E13) to these fixes.

v2.8.6 — added runtime workflow and artifact closure gate.
  added C31: Runtime Work Cycle mirrored into AGENTS.md so owner prompts stay short.
  updated C4/C13: runtime-critical workflow and Artifact Closure Gate mirrored in AGENTS.md.
  updated C9: Artifact Closure Gate (Task/ADR/Status/Traceability) before completion commits.
  updated C19: committed work reports include task/ADR closure status, local commit hash, and push status.
  updated C25: added device and package lifecycle commands.
  updated E4/E13: explicitly banned generic durable implementation plan files.

v2.8.5 — simplified snapshot operation and added canonical-repo self-hosting.
  changed C3: default project snapshot is now two files (`harness-common.md` + `harness-mode.md`), not a flat bundle.
  added C3: agent must create/update `harness-version.json`; owner should not maintain it manually.
  changed C3: flat bundle is optional only when a specific AI service needs one; no default dist/build step.
  added C30: canonical `ysda-harness` repo uses versionless active standards, Git history, and ADRs instead of file hoarding.

v2.8.4 — added CI/CD artifact retention and release-artifact policy.
  added C29: project-neutral CI/CD build artifact retention, rolling latest release, signing/secrets and docs rules.
  updated C25: profile/variant command semantics (`build release`, `install release`) and unsigned artifact handling.
  synced Init/Adoption with CI/CD discovery and short invocation guidance.

v2.8.3 — polished common/init/adoption split after project-local ysdadev rollout.
  updated C3: canonical 3-file source set + project-local sealed flat snapshot/checksum discipline.
  updated C25: explicit project-local ysdadev invocation; legacy global/portfolio ysdadev retired to prevent shadowing.
  inherits v2.8.2 common extraction, ysdadev contract+gating, Fast MVP, compact output.

v2.8.2 — extracted shared core from Init and Adoption standards.
  contains all reusable rules (C0–C28). Init/Adoption now reference Common §Cn and hold only lifecycle-specific content.
  includes snapshot discipline (C3), ysdadev contract+gating (C25), Fast MVP (C15), compact output (C19).
```
