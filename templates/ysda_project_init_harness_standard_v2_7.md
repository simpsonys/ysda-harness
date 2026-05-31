# YSDA Project Init Harness Standard v2.7

> Bootstrap/reference document. Do not load this full document during normal project work (see §1).
> Project-neutral and AI-provider-neutral standard. Project-specific examples must be generated in the target repository, not hardcoded here.
> Consolidates v2.4 base + v2.5 (concept capture / task / qna-log / ID / non-trivial) + v2.6 (field backflow from real projects) + v2.7 (execution-friction tuning: large user-visible milestones, Fast MVP exception, capture noise control, DevTool non-orchestration stance).

---

## 0. Purpose

This harness makes AI-assisted projects understandable, reviewable, and resumable.

Core principle:

> Do not just build with AI. Build a system where AI work leaves understandable traces — so the owner is never forced to choose architecture or implementation options without a readable artifact first.

This standard exists because the same patterns keep being reinvented per project (project map, history, AI context handoff, token saving, devtools-as-skills). Standardizing terminology, structure, and workflow makes projects consistent across an owner's portfolio and shareable with others.

### 0.1 Project-neutrality rule

The standard must not hardcode a specific project, product, repo, platform, framework, or domain.

Allowed: generic placeholders (`<project-name>`, `<core-feature>`, `<platform>`), conditional examples ("for Android apps", "for data pipelines"), reusable categories (external input, private data, sync, export, release).

Not allowed: concrete project/repo names, domain-specific feature names, generated artifact names from one project.

### 0.2 Documentation namespace and folder budget rule

Default documentation namespace is `doc/` (concept notes, glossary, project context, observations, research notes). Do not create `docs/` unless the repo needs a hosted documentation site.

Recommended top-level structure:

```text
AGENTS.md
README.md
workflow/        # STATUS, NEXT, roles, I/O contract, artifact registry, traceability
spec/            # feature specs
arch/            # ADRs and final architecture
quality/         # quality bar, technical debt register
qa/              # test plan, test cases, sample inputs, manual checklist
tasks/           # implementation tasks
reports/         # progress, qna-log, evaluation reports
doc/             # concept / reference notes
ops/             # debugging / operation notes
release/         # release checklist / notes
.agents/         # provider-neutral skills/workflows
```

Optional: `model/` (full domain-model work only), `docs/` (hosted documentation site only), `maintenance/` (repo hygiene).

Avoid new top-level folders unless listed here, required by the platform, requested by the owner, or needed to separate clearly different artifact types. If both `doc/` and `docs/` exist, choose one canonical namespace (prefer `doc/`), stop creating files in the other, and migrate gradually.

---

## 1. Bootstrap vs Runtime rule

This is the single most important rule for keeping daily token/latency cost low: **the full harness is a bootstrap reference, not a per-task input.**

### 1.1 Bootstrap/reference use

This document is read only when: initializing a new project, retrofitting the harness into an existing project, upgrading the harness, or when the owner explicitly asks.

### 1.2 Runtime context rule

During normal work, the agent reads only:

1. `AGENTS.md`
2. `workflow/STATUS.md`
3. the active spec / ADR / task directly relevant to current work
4. task-specific skill/workflow files only when needed

Do not read the full harness during normal work. Do not restate large project documents in responses (see §24).

---

## 2. User-facing language rule

Owner-facing output is Korean-first. Use English for filenames, commands, APIs, identifiers, status tokens (`Proposed`, `Accepted`, `Rejected`, `Blocked`), and code-facing terms. `workflow/STATUS.md` is an owner dashboard and is Korean-first. Compact output (§24) does not mean English.

---

## 3. Required runtime artifacts

### 3.1 Minimum bootstrap artifacts

A newly initialized project creates/updates:

```text
AGENTS.md
README.md
workflow/STATUS.md
workflow/artifact-registry.md
workflow/ROLES.md
workflow/IO-CONTRACT.md
workflow/traceability-matrix.md
quality/quality-bar.md
reports/progress.md
reports/qna-log.md
doc/
```

Source of truth: `AGENTS.md`, `workflow/STATUS.md`, `workflow/ROLES.md`, `workflow/IO-CONTRACT.md`.

Provider adapters are optional thin wrappers: `CLAUDE.md`, `GEMINI.md`, `CODEX.md`, `.cursor/rules/*`, `.agents/skills/*`, `.agents/workflows/*`.

At bootstrap, generate the spec/ADR/task/concept rules (§10/§11/§12/§13) as thin skills under `.agents/skills/` (e.g. `spec-writer.md`, `adr-writer.md`, `task-writer.md`, `concept-capture.md`). Skills point back to these sections; do not duplicate the full text.

---

## 4. Minimal execution prompt

```text
Prompt: Init Project Harness

Local: <local-project-path>
Git: <git-remote-or-none>
Purpose: <project purpose>

첨부 Init Harness 기준으로 초기화만 해줘.
제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

If attachments are unreliable, add: `Harness path: <path-to-this-standard>`.

---

## 5. Workflow dashboard rule

`workflow/STATUS.md` is the single-page owner dashboard. It shows: 현재 단계, 현재 milestone, 구현 가능 여부, 대기 중인 결정, Blocker, 읽어야 할 핵심 문서, 다음 액션, 다음 액션의 Decision brief 요약, Checkpoints.

### 5.1 STATUS next-action and checkpoint format

When the next action is ADR/spec review, include the brief directly:

```markdown
## 다음 액션
- `ADR-004` 검토 필요.
  - 추천안: <Decision brief의 Recommended 요약>
  - 이유: <Why 요약, 1~2줄>
  - 선택: 승인 / 수정 / 반려

## Checkpoints (나중에 검토)
- `ADR-CAND-002` (Medium): <한 줄> → 트리거: 다음 milestone
- `DEBT-003` (Low): <한 줄> → 트리거: 해당 영역 수정 시
```

Simple decisions should be decidable from STATUS without opening the full ADR. For risky decisions, state "문서 확인 권장". Do not merely say "review ADR-004".

---

## 6. Phase checklist rule

Expose phase progress, but do not force personal projects into an 8-phase enterprise process. Default lightweight checklist:

```markdown
## Phase checklist
- [ ] Phase 0 — Harness 초기화 → AGENTS.md, workflow/STATUS.md
- [ ] Phase 1 — 문제/목표 정의 → spec/*, quality/quality-bar.md
- [ ] Phase 2 — 핵심 결정 → arch/adr-* (Proposed → Accepted)
- [ ] Phase 3 — 최종 구조 → arch/final-architecture.md
- [ ] Phase 4 — 구현 준비성 → tasks/*, qa/test-plan-*, qa/test-cases-*
- [ ] Phase 5 — 구현 sprint → code + tests + reports/progress.md
- [ ] Phase 6 — 평가/수정 → reports/eval/*, qa/manual-test-checklist.md
- [ ] Phase 7 — release/readiness → release/release-checklist.md
```

For training, certification, architecture evaluation, or high-risk systems, the agent may expand to a full 8-phase architecture workflow. Do not use it by default for small personal projects.

---

## 7. Phase Runner (safe auto-sprint)

A bounded automation that advances work without harming owner understanding. Task decomposition is for agent execution/review/rollback (§12), but user-visible milestones stay large enough to feel meaningful. Owner stop happens only at risk gates. Multi-agent parallel orchestration is NOT default (§8); UX/QA are roles invoked at gates, not autonomous parallel agents.

Marker file `workflow/NEXT.md`:

```text
Current next phase:
<phase prompt 또는 task 경로>

After successful completion:
<다음 phase 경로 또는 none>

Instruction:
현재 phase만 실행한다. 명시적 새 지시 없이는 다음 phase로 넘어가지 않는다.
```

Runner rules:

1. Read `AGENTS.md`, `workflow/STATUS.md`, `workflow/NEXT.md`, and the active phase artifacts.
2. Execute exactly one phase. Never chain, even on success.
3. Advance the marker only if validation passed (or failures are explicitly documented as environment-specific and acceptable).
4. On real code/test failure: do not advance; record exact failure + next action in STATUS/progress.
5. Do not execute the newly advanced phase in the same run.
6. If marker parsing fails, stop and ask the owner to fix it.
7. Report per §24: completed phase / validation result / whether marker advanced / next phase / suggested commit.

Automation ceiling: "one phase, advance only on green, never chain." Anything beyond harms owner understanding and is disabled by default.

---

## 8. Roles (`workflow/ROLES.md`)

| Role | Responsibility | Default usage |
|---|---|---|
| Owner | 목적, 승인, trade-off 최종 판단 | Always |
| Planner | spec/task/phase 제안 | When planning |
| Architect | ADR, final architecture, quality trade-off | Architecture decisions |
| Implementer | code implementation | Implementation |
| Evaluator / QA | test plan, TC, evaluation report | Before/after implementation |
| UX Reviewer | UX flow, wording, interaction friction | UI-facing work only |
| Documenter | docs/status/registry cleanup | When docs change |

MultiAgent is optional, not default. Use multiple roles only when separation improves quality: architecture trade-off, privacy/security/storage risk, UI/UX review, post-implementation evaluation, repeated failure after 2 attempts.

## 9. I/O contract (`workflow/IO-CONTRACT.md`)

Every role has explicit input/output expectations and "must not do" boundaries.

| Role | Inputs | Outputs | Must not do |
|---|---|---|---|
| Planner | STATUS, active spec, owner request | task proposal, next-artifact list | implement code |
| Architect | spec, quality-bar, previous ADRs | `arch/adr-*`, `arch/final-architecture.md` | mark ADR Accepted without owner approval |
| Implementer | accepted ADRs, final architecture, task, test plan | code, tests, build result | change architecture silently |
| Evaluator | task, TC, built app, logs | `reports/eval/*`, bug list | rewrite product code unless asked |
| Documenter | changed files, decisions, eval result | STATUS, registry, progress | invent decisions |

This prevents "agent가 알아서 했는데 뭘 했는지 모름" 상태.

---

## 10. Spec rule

Specs are short, concrete, reviewable. Use specific filenames:

```text
spec/spec-001-<specific-title>.md
```

Avoid broad files (`spec/product-spec.md`, `spec/all-requirements.md`). A spec includes: 목적, 포함 범위, 제외 범위, user-visible behavior, acceptance criteria, related ADRs/tests. Task 분할은 §12, 개념 문서화는 §13.

---

## 11. ADR rule

### 11.1 Two-step protocol

```text
Status: Proposed → owner review → Accepted / Rejected / Superseded → implementation
```

Do not ask the owner to choose options without first writing a readable `Proposed` ADR. Superseding ADRs link the superseded one.

### 11.2 ADR format

```markdown
## Decision brief
Recommended: <추천안>
Why: <짧은 이유>
Owner action: review / approve / revise / reject before implementation.

## Decision drivers
- 이 결정이 만족시키려는 quality bar / 제약 (quality/quality-bar.md 참조)

## 대안 비교
| 대안 | <driver-1> | <driver-2> | 복잡도 | 리스크 | 비고 |
|---|---|---|---|---|---|
| A (추천) | … | … | … | … | … |
| B | … | … | … | … | … |
| C | … | … | … | … | … |
```

Decide by driver-based comparison, not "A가 나아 보임" narrative.

### 11.3 Alternative limit

Minimum 2, normal/maximum 3. Hybrid/phased details go inside the most relevant option, not as extra alternatives.

### 11.4 Visual

Tables by default; Mermaid when it makes the decision clearer. ADR is not a long essay.

---

## 12. Task rule

```text
tasks/task-{nnn}-<specific-title>.md
```

One task = one reviewable / committable / rollbackable unit. Required fields: 목적, 연결(spec/ADR/TC), 작업 내용, Definition of Done, Rollback.

Task decomposition is for agent execution, review, commit, and rollback. User-visible milestones must remain large enough to feel meaningful. Do not create micro-checkpoints or checkpoint A/B/C style external stages unless there is a real risk gate.

Separate two granularities:

| Axis | Basis | Frequency |
|---|---|---|
| Task decomposition | 추적·이해·복구 단위 | as small as useful |
| User-visible milestone | 사용자가 체감할 수 있는 기능/흐름 단위 | large |
| Owner stop (checkpoint) | risk gate only | rare |

Owner stop only for: data-loss risk, schema/migration, external auth, deploy, real-user-data write/apply, ADR-needing decision, public release, 2 consecutive failures. Otherwise auto-proceed within the current milestone/task flow and update STATUS. Do not spam tiny user-facing checkpoints.

## 13. Concept capture rule

When the owner asks a conceptual/technical question during project work, do not only answer:

1. Answer in Korean.
2. Persist to `doc/{title}.md` (specific title, one topic per file).
3. Register in `workflow/artifact-registry.md`.

`doc/{title}.md`: 핵심(2~4줄) / 이 프로젝트와의 관련성 / 선택지·trade-off(있으면) / 참고. Concise. Exception (see §14): trivial command/syntax, generic AI questions, and off-project questions are not turned into docs — handle them in a separate AI chat.

Persist only reusable, project-relevant knowledge. Do not capture one-off debugging chatter, transient preferences, already-known commands, or external research that does not change this project.

> Purpose: prevent "AI가 끝냈는데 나는 모름" without turning the repo into a chat transcript archive.

## 14. Q&A logging rule

```text
reports/qna-log.md   # append-only
```

Log project-related Q&A and decision rationale only when it helps future project work: architecture discussion, clarifications, attempt→failure→cause, owner decisions, and unresolved assumptions. Promote: reusable concept → `doc/{title}.md` (§13); structural decision → ADR (§11); leave a link in qna-log.

Exclude: trivial command/syntax, one-off debugging chatter, generic AI questions, external research that does not affect this project, and off-project questions (separate AI chat). Per session, `qna-log.md` should normally add ≤ 5 entries. Format: `날짜 / Q 요약 / A·결론 요약 / 연결 문서`. Do not pollute STATUS.

## 15. ID allocation rule

All numbered artifacts (`spec`, `adr`, `task`, `QS`, `TC`, `eval`): scan the directory, allocate `max + 1`. No reuse, no renumber, no gap-filling. On suspected collision, stop and report. Prevents collisions across PC/mobile/multi-agent/multi-session work.

---

## 16. Final architecture rule

Before implementation, accepted ADRs are integrated into:

```text
arch/final-architecture.md
```

Shows: final runtime structure, key components, data flow, accepted ADR summary, implementation boundaries, explicit non-goals, test/evaluation hooks, Mermaid diagram when useful. Implementation should not begin without this for a non-trivial project (§21), except under the Fast MVP exception (§21.1).

---

## 17. Quality Bar Lite

```text
quality/quality-bar.md
```

Limit to 5–7 bars. Recommended categories: Data Safety, Privacy, Testability, Observability, Recoverability, Simplicity, Maintainability. For projects handling personal/financial/health/credential/customer/private raw data, Data Safety / Privacy / Testability / Observability are mandatory.

### 17.1 Measurable reference (non-blocking)

Reasonable default metrics when making a bar measurable. Not blocking; apply only to architecturally significant bars (those driving an ADR).

| Category | 측정 예시 |
|---|---|
| Data Safety | write 실패/중단 시 원본 무손실; 파괴적 연산에 복구 경로(backup/undo/trash) |
| Privacy | 민감 원문이 repo·log·외부 전송에 평문으로 남지 않음 |
| Testability | 외부 도구/네트워크 없이 핵심 로직 테스트 가능; 핵심 경로 TC 존재 |
| Observability | 실패 시 원인 식별 가능한 로그/상태; 에러가 silent하지 않음 |
| Recoverability | 삭제/오류/migration 후 직전 상태로 복귀 가능; rollback 문서화 |
| Simplicity | MVP 핵심 경로에 불필요한 추상화/의존성 없음 |
| Maintainability | 다음 session이 STATUS + 해당 spec/ADR만으로 재개 가능 |
| Performance (해당 시) | 주요 작업 체감 지연 기준선 (예: 로컬 명령 응답 < N초) |

---

## 18. Traceability Lite

```text
workflow/traceability-matrix.md
```

Ensure every important feature has a decision and a test. Keep it short.

| Need / Feature | Spec | ADR | Quality Bar | Test Case | Status |
|---|---|---|---|---|---|
| Core input capture | `spec-001` | `ADR-002`,`ADR-003` | Data Safety, Testability | `TC-001` | Planned |

---

## 19. Test and evaluation gate

Before implementation, non-trivial work (§21) normally has:

```text
qa/test-plan-001-<title>.md
qa/test-cases-001-<title>.md
```

For low-blast-radius personal MVPs, the Fast MVP exception (§21.1) may defer full test-plan/test-cases until before real-data migration, destructive write/apply, public release, schema change, multi-device sync, or irreversible storage change.

For projects receiving external inputs/events/webhooks/files/messages/Intents/CLI args/API requests, cover: valid input, missing required field, malformed input, duplicate input, persistence check, UI/state update, export/delete/archive behavior, privacy boundary.

After implementation: `reports/eval/eval-001-<title>.md` reporting build/test result, passed/failed TC, manual smoke result, known issues, next fix.

## 20. Manual test and debugging docs

Before MVP release create: `qa/manual-test-checklist.md`, `qa/sample-inputs.md` (or `qa/fixtures/*`), `ops/debugging-guide.md`, `release/release-checklist.md`.

### 20.1 `qa/sample-inputs.md`

Make testing possible without external automation where practical. Include reproducible command examples (CLI, curl, adb, fixtures, local scripts).

### 20.2 `ops/debugging-guide.md`

Include: how to reproduce, log tags, relevant platform commands, data/export location, common failure causes, recovery steps.

## 21. Trivial / non-trivial判정 rule

Gates (§16, §19, §22) apply to non-trivial work. Treat as non-trivial if any of: (a) persistence/schema change, (b) external IO / network / API / webhook / file-message intake, (c) security/privacy/credential, (d) data migration/deletion, (e) change spanning ≥2 modules/files, (f) hard-to-reverse operation. Otherwise trivial — proceed with a task only, no separate ADR/final-architecture required.

### 21.1 Fast MVP exception

For low-blast-radius personal MVPs, do not block the first working version on full architecture/test artifacts. Use this only when failure is easily reversible, no real user data is mutated in place, and the owner explicitly wants speed over complete upfront design.

Minimum before first implementation:

```text
AGENTS.md
workflow/STATUS.md
quality/quality-bar.md
one short spec or task
qa/manual-test-checklist.md
```

Require full `arch/final-architecture.md`, `qa/test-plan-*`, and `qa/test-cases-*` before: real-data migration, destructive write/apply, public release, schema change, multi-device sync, irreversible storage change, credential/auth handling, or any ADR-level decision. Record the exception and the later gate trigger in `workflow/STATUS.md`.

## 22. Implementation Readiness Gate

Before product code, verify present: `AGENTS.md`, `README.md`, `workflow/STATUS.md`, active spec, accepted ADRs, `arch/final-architecture.md`, `quality/quality-bar.md`, `qa/test-plan-*`, `qa/test-cases-*`, task file. If any required artifact is missing, do not implement — create the missing review artifact first and stop for owner review if a decision is required.

Exception: under §21.1 Fast MVP, use the minimum artifact set and record which full gates are deferred. Do not use Fast MVP for real-data mutation, destructive operations, public release, schema/migration, credential/auth handling, or multi-device sync.

---

## 23. Proactive next-artifact rule

If the next action is to create a review artifact (spec/ADR/doc/test plan/final architecture/quality bar/status update), create it — do not merely recommend. But: keep ADRs `Proposed`, do not implement code before approval, do not mark `Accepted` without owner approval.

## 24. Compact Output Contract

Default for all agents; override only when diagnosing a failure that needs more detail.

Omit: full diffs, full file contents, long command logs, unchanged code, restated project documents (no re-quoting AGENTS/STATUS/spec), intermediate reasoning.

Include: one sentence per meaningful change (what/why); validation as command + PASS/FAIL only; on failure, failing command + concise cause + exact next action; code references as path + line range.

Length: passing tasks ≤ 30 lines; failing tasks add only diagnostic lines. Especially enforced on mobile-displayed, quota-sensitive, and multi-agent handoff sessions (where history/commit body is the permanent record). Default response shape:

```markdown
수정한 파일:
- ...
현재 상태:
- ...
다음 액션:
- ...
```

Do not repeat compliance checklists ("구현 안 함", "push 안 함"). Mention non-actions only when the owner asked, a stop gate blocked work, or safety/data-loss/ambiguity requires notice.

## 25. Git and safety rules

- Do not push without explicit owner approval. Do not overwrite remotes silently; on remote mismatch, stop and ask.
- Do not delete data or migration paths without an ADR.
- Do not store private raw data in repo docs; use redacted examples.

### 25.1 External / real user data gate

Real user data (external-path notes, financial, health, documents) is not source code.

- Do not copy into the repo or commit it.
- Audit/migration tools take the data path as an explicit argument (no auto-discovery).
- Audit tools are read-only; migration tools are dry-run first.
- Real-data apply requires all four: backup confirmation, reviewed clean dry-run report, explicit approval phrase, owner's direct execution.
- Write previews to a separate output path; never edit in-place without approval. A read-only approval phrase does not authorize apply.

## 26. Security Model (conditional — untrusted input / codegen / AI output / plugins)

Apply only when the project handles external input or generated artifacts as executable.

Core path:

```text
intent → typed plan → validation → dry-run preview → confirmation → execution → transaction log
```

- Natural-language / external input never directly mutates files/system; convert to a deterministic, validated, previewed, approved plan.
- Generated output (AI, templates, pasted data) is draft only — never auto-installed/executed/imported/reloaded.
- Data-only bundles reject executable file types; code bundles are inspected/installed without importing or executing code.
- Plugins/extensions enforce declared permissions on official API surfaces; loaded code is still untrusted (not a full OS sandbox).
- Secrets come from environment variables, not repo files. Do not send local file contents / directory trees / secrets by default. AI providers optional, disabled by default (offline mock excepted).

## 27. Release surface separation + Documentation impact (conditional — public distribution)

Apply only when shipping publicly while keeping source/prompts private.

### 27.1 Private source / public release split

GitHub visibility is per-repo, not per-branch, so use two repos:

- Private source: code, tests, prompts, `AIHistory/`, internal docs, full history, reference code, local config/secrets.
- Public release: release artifacts, curated public docs, release notes, checksums.

Never publish: internal implementation detail, AI prompt text / `AIHistory/`, internal-only branches, secrets, reference detail. Manage public files via an allowlist; verify staging for omissions. Release tokens are fine-grained, public-repo-scoped, never committed.

### 27.2 Documentation impact rule

On user-facing change, check whether docs need updating. If not, record `Documentation impact: none` + reason in the commit body. A lightweight gate that prevents doc-sync misses without forcing doc churn.

---

## 28. README rule

`README.md` is the entry point for humans and agents, but not stale boilerplate.

### 28.1 When to create

Do not write a full README at the very beginning. Create/substantially update during implementation readiness, after: `workflow/STATUS.md`, active spec, accepted critical ADRs, `arch/final-architecture.md`, `quality/quality-bar.md`, `qa/test-plan-*` or `qa/test-cases-*`. A minimal placeholder noting "design in progress" or "Fast MVP in progress" is allowed at bootstrap.

### 28.2 Required content

Project name + one-line purpose; current status link to `workflow/STATUS.md`; MVP scope + explicit non-goals; quick start/build/run/test commands when available; architecture summary link to `arch/final-architecture.md`; documentation map (relative links); repository structure; data/privacy/safety notes when relevant; development workflow + harness note; release/usage notes when available.

### 28.3 Documentation map

README is a map, not a duplicate. Use relative links to source artifacts (STATUS, artifact-registry, final-architecture, quality-bar, spec/, arch/, qa/, tasks/, doc/, ops/debugging-guide, release/).

### 28.4 Update rule

Update README when: implementation readiness reached, a major architecture decision changes, build/run/test commands change, release or user workflow changes, folder structure changes. Not for every tiny implementation change.

---

## 29. Existing project retrofit mode

For existing projects, do not force full retroactive documentation. The first goal is visibility, not refactoring. Use the companion **Existing Project Harness Adoption Standard** for full retrofit (modes, baseline ADR, hidden-decision discovery, checkpoint mechanism). Minimum here:

```text
AGENTS.md
workflow/STATUS.md
workflow/ROLES.md
workflow/IO-CONTRACT.md
workflow/artifact-registry.md
quality/quality-bar.md
doc/current-state.md
arch/adr-000-existing-architecture-baseline.md
```

Then apply spec/ADR/test rules only to new work going forward. Legacy/technical debt becomes a checkpoint (§5.1), not a blocking gate.

---

## 30. Provider adapter guidance

### 30.1 Codex / OpenAI
`AGENTS.md` is the main runtime rule file. Project init / architecture risk → high reasoning; routine implementation → medium.

### 30.2 Claude Code
`CLAUDE.md` is a thin adapter pointing to `AGENTS.md` and `workflow/STATUS.md`. Do not duplicate the harness.

### 30.3 Cursor
`.cursor/rules/*` thin adapters only. Slash-command behavior maps to existing workflow files.

### 30.4 Antigravity / Gemini
Use `.agents/skills/*` and `.agents/workflows/*` for role-specific workflows if supported. Keep `AGENTS.md` and `workflow/STATUS.md` as source of truth.

### 30.5 Code Assist Mode routing

Each phase/task routes model + execution mode by risk. Include in coding prompts:

- Mode: local / server
- Assistant: recommended model (Codex: version + reasoning level, e.g. `Codex 5.5 High`)
- Reasoning / Risk: reasoning strength + task risk
- Plan Mode first (read/plan before act, act after approval) for: schema/migration, sync, auth/credential, external/real data, broad refactor, rollback-sensitive
- When to switch: criteria for changing model/mode on risk or scope change

Example routing: broad analysis/docs = analysis-tuned model, read-only; routine implementation = coding-tuned model, medium; risk-adjacent = high reasoning + Plan Mode first.

---

## 31. DevTool contract

Project devtools (e.g. `DevTool<Project>.ps1`, shell scripts, Gradle/NPM tasks, Makefiles, or provider-native skills) are the project's "skills" — concrete automation the agent and owner invoke. Standardize the **contract**, not the implementation: each project keeps its own stack-specific adapter, but uses a common command vocabulary and safety semantics.

Do not build a unified cross-project DevTool or portfolio-level orchestrator by default. The orchestrator itself becomes another project to maintain and can recreate the same friction it was meant to remove. Rely first on AI provider-native agent / skill / MCP / project-instruction mechanisms plus small project-local adapters. Create a portfolio-level orchestrator only if repeated manual friction remains after multiple projects prove the same need.

Recommended command vocabulary:

| Command | Meaning |
|---|---|
| `status` | repo + process state |
| `check` / `preflight` | validation gate: diff-check + tests |
| `diff-summary` | compact changed-file view |
| `commit` / `safe-commit` | staged commit via SuggestedCommit; runs preflight first |
| `integrate` | fast-forward merge of a green feature branch into main |
| `push` | push current branch (explicit, gated) |
| `phase-start` / `phase-complete` | archive history + create/append snapshot |

Safety semantics (standard):

- No push without owner approval (§25). Validate without requiring secrets.
- Real-data / migration commands follow §25.1 (explicit path arg, dry-run first, backup-first, approval phrase).
- Generated/AI operations follow §26 when applicable.
- When the devtool script itself changes, syntax-validate it before reporting success.
- Output follows §24 (PASS/FAIL, no full logs).

---

## Appendix A. Init prompt

See §4.

## Appendix B. v2.6 Retrofit / Upgrade Prompt

```text
Prompt: Apply YSDA Init Harness v2.6 Delta

현재 프로젝트에 YSDA Init Harness v2.6 기준의 필요한 보강만 적용해줘.
제품 코드 구현/수정 금지, dependency 추가 금지, schema 생성 금지, remote push 금지,
Proposed ADR을 승인 없이 Accepted로 바꾸지 말 것.

해야 할 일:
1. AGENTS.md에 Runtime Context Rule(§1.2), Documentation Namespace(§0.2), Compact Output Contract(§24),
   Agent I/O(§8/§9), Quality Bar Lite(§17), Traceability(§18), Implementation Readiness Gate(§22),
   Concept capture(§13), Q&A logging(§14), ID allocation(§15)을 반영.
2. doc/docs 중복 정리(기본 doc/). 선택 안 한 namespace에는 새 파일 금지.
3. workflow/STATUS.md를 한국어 dashboard로 유지(§5), Checkpoints 블록 포함.
4. workflow/ROLES.md, IO-CONTRACT.md, traceability-matrix.md, reports/qna-log.md 생성/갱신.
5. quality/quality-bar.md(§17), arch/final-architecture.md(없으면) 생성.
6. 현재 milestone에 맞는 qa/test-plan-001-*, qa/test-cases-001-* 없으면 생성.
7. 해당되면: workflow/NEXT.md(§7), Security Model(§26), Release 분리(§27) 모듈을 켠다.
8. DevTool은 통합하지 말고 §31 command vocabulary/safety semantics만 점진 정렬. provider-native agent/skill/MCP를 우선 활용.
9. Fast MVP exception(§21.1)을 적용한 경우 STATUS에 deferred gate와 trigger를 명시.
10. workflow/artifact-registry.md, reports/progress.md 갱신.

응답 형식: 수정한 파일 / 현재 상태 / 다음 액션. (§24 적용)
다음 액션에 ADR/spec/test 검토가 필요하면 Decision brief 1~2줄 요약 포함.
```

---

## Changelog

```text
v2.7 — execution-friction tuning after real project usage.
  changed: DevTool contract now explicitly avoids a unified cross-project orchestrator by default;
           standardize command vocabulary/safety semantics only and prefer provider-native skills/MCP.
  added: Fast MVP exception (§21.1) for low-blast-radius personal MVPs.
  upgraded: Task rule to keep user-visible milestones large while allowing rollbackable internal tasks.
  upgraded: Concept capture and qna-log with project-relevance/noise caps.

v2.6 (consolidated) — merge of v2.4 base + v2.5 + v2.6 backflow; weak parts strengthened.
  added: §7 Phase Runner, §12 Task, §13 Concept capture, §14 Q&A logging, §15 ID allocation,
         §21 trivial/non-trivial, §26 Security Model, §27 Release separation + Doc impact, §31 DevTool contract.
  upgraded: §18→§24 Compact Output Contract, §25.1 external-data gate, §30.5 Code Assist Mode routing,
            §11.2 ADR driver matrix, §17.1 measurable reference.
  fixed: section numbering (prev 14.x/20.x mislabels), retrofit docs/→doc/, forward-references resolved.
```
