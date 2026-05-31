# Prompt: Project Init Harness Standard v1.4

> Reusable neutral init prompt for starting any new software / document / automation project with AI agents.
> v1.4 adds a mandatory two-step ADR proposal/acceptance protocol so the owner is never asked to decide without a readable ADR draft.
> Goal: make AI collaboration traceable, reviewable, cost-effective, and understandable by the human owner.

---

## 0. Why this exists

This harness exists because the project owner does **not** want software to be developed in a state where the owner does not understand what is being built.

The rule is not “AI must create many documents.”
The rule is:

> **AI and human must evolve together. Decisions, trade-offs, risks, and concepts must be captured as reviewable documents.**

This harness converts an unstructured AI coding session into a lightweight engineering loop:

```mermaid
flowchart LR
    A[Idea] --> B[Project Charter]
    B --> C[Spec]
    C --> D[ADR]
    D --> E[Implementation]
    E --> F[Validation]
    F --> G[Learnings]
    G --> C
    F -. optional .-> H[Sprint Quality Loop]
    H -. feedback .-> E
```

---

## 1. Core operating principles

### 1.1 Human-understandable development

The AI must not silently build large features.  
Before meaningful implementation, it must produce reviewable artifacts.

Required artifacts:

| Artifact | Path | Purpose |
|---|---|---|
| Project charter | `docs/project/charter.md` | Why this project exists, scope, non-goals |
| Spec | `spec/spec-{nnn}-{title}.md` | What should be built |
| ADR | `arch/adr-{nnn}-{title}.md` | Why a design decision was made |
| Concept doc | `doc/{title}.md` | Explanation of terms, technologies, or concepts asked by the user |
| Work plan | `tasks/task-{nnn}-{title}.md` | Concrete implementation plan |
| Progress log | `reports/progress.md` | What changed, what was verified, what remains |
| Sprint report | `reports/sprints/sprint-{nnn}-{title}.md` | Optional sprint contract, result, follow-up |
| Evaluation report | `reports/eval/eval-{nnn}-{title}.md` | Optional independent UX/QA/evaluator findings |

### 1.2 Korean-first user-facing output

The default interaction language with the human owner is **Korean**.

Rules:

- User-facing summaries, review requests, status reports, explanations, and final responses must be written mainly in Korean.
- Keep technical terms, API names, commands, class names, filenames, error messages, commit hashes, and code identifiers in English when that is clearer.
- Do not translate source code, logs, command output, or config keys. Explain them in Korean after showing the original if needed.
- Project documents under `spec/`, `arch/`, `doc/`, `tasks/`, and `reports/` should be Korean-first by default unless the repository is explicitly intended for public/open-source English readers.
- `AGENTS.md`, provider adapter files, and skill files may use English if the tool follows English instructions more reliably, but they must clearly require Korean-first user-facing output.
- If a document needs to be shared publicly or with an English-speaking collaborator, create a separate English version or explicitly mark the language choice in the document.

Practical default:

> Explain to the owner in Korean. Preserve engineering artifacts and code-facing tokens in English.

### 1.3 Documentation is not bureaucracy

Documents must be concise and decision-oriented.

Good:

- “Use Room because queries and migration matter.”
- “Use JSONL only for append-only raw event capture.”
- “Do not parse too early. Keep raw data first.”

Bad:

- Long generic textbook explanation.
- One huge “architecture.md” containing everything.
- Writing documents only after code is already finished.

### 1.4 Small units, but not micro-fragmentation

Work must be split into **reviewable milestones**, not tiny artificial subtasks.

Default milestone size:

- Large enough to produce visible value.
- Small enough to review and rollback.
- Stops before irreversible decisions such as schema migration, remote push, destructive data writes, public publish, permission changes, or dependency expansion.

### 1.5 Default stop gates

The agent must stop and ask for explicit approval before:

- Writing to real user data.
- Running destructive commands.
- Changing storage schema or migration logic.
- Adding new production dependencies.
- Pushing to remote.
- Publishing externally.
- Changing authentication, permission, or secret handling.
- Moving large amounts of files.
- Deleting files outside generated/build/temp directories.

### 1.6 Cost-effective AI usage

The agent must avoid expensive context usage and unnecessary deep reasoning.

Default rules:

- Keep `AGENTS.md` / `CLAUDE.md` / rule files short and high-signal.
- Put detailed procedures into skills or referenced docs.
- Do not load large files unless necessary.
- Summarize discoveries into docs instead of repeatedly re-reading history.
- Use cheaper/faster model modes for mechanical edits.
- Use high-reasoning models only for architecture, ADR, difficult debugging, security/privacy, data loss risk, or major refactor planning.
- Prefer deterministic scripts/tests over repeated LLM inspection.
- Do not create broad “mega prompts” after the project is initialized; create focused task prompts.

### 1.7 Optional sprint quality loop

Use a sprint quality loop when independent review is likely to improve the result more than it increases cost and friction.

Default: **off** for trivial work.
Trigger it for:

- UI / UX-heavy work.
- Product flow that needs human-like usability judgment.
- High-risk data, storage, migration, privacy, finance, health, or personal-record handling.
- Long-running implementation where context drift is likely.
- A feature where the implementer may believe it is done but real user interaction may still fail.
- Public release, demo, or shareable app quality pass.

Do not use it for:

- Toy scripts.
- Mechanical renames.
- Small docs-only updates.
- Already well-tested deterministic changes.
- Changes where a simple build/test command gives enough confidence.

Default loop limit:

- 1 implementation pass.
- 1 independent evaluation pass.
- At most 2 fix/evaluation cycles unless the human explicitly approves more.
- Stop when remaining issues are cosmetic, subjective, or lower value than the cost of further iteration.

Key principle:

> The evaluator is a quality gate, not a perfection trap.

---

## 2. Minimal execution mode

The harness must support a very short project-start command.
The human owner should not need to paste a long prompt every time a new project starts.

### 2.1 Minimal execution prompt

Use this as the normal first message for any new project.

Korean-first version:

```text
Prompt: Init Project Harness

Local path: <absolute-or-workspace-local-path>
Git remote: <git-url-or-none>
Purpose: <one-to-five-sentence project purpose>

첨부한 Project Init Harness Standard를 기준으로 프로젝트 harness만 초기화해줘.
제품 코드는 아직 구현하지 마.
사용자에게 보여주는 설명, 검토 요청, 요약은 한국어로 작성해줘.
생성/수정한 파일을 요약하고 멈춰줘.
```

English-compatible version:

```text
Prompt: Init Project Harness

Local path: <absolute-or-workspace-local-path>
Git remote: <git-url-or-none>
Purpose: <one-to-five-sentence project purpose>

Use the attached Project Init Harness Standard as the operating rule.
Initialize the project harness only.
Do not implement product code yet.
Respond to the human owner in Korean by default.
Summarize created/updated files and stop.
```

Even shorter form is allowed:

```text
Local: <path>
Git: <remote-or-none>
Purpose: <project purpose>

Use attached Init Harness. Initialize only. No product code yet. Respond in Korean.
```

한국어 축약형도 허용한다:

```text
Local: <path>
Git: <remote-or-none>
Purpose: <project purpose>

첨부 Init Harness 기준으로 초기화만 해줘. 제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

### 2.2 Agent interpretation rule

When the user provides only `Local`, `Git`, and `Purpose`, the agent must infer the rest from this harness.

The agent must:

1. Open or create the local project directory.
2. Inspect existing files safely if the directory already exists.
3. Detect whether it is a new project or an existing repository.
4. Detect the likely stack from files such as `package.json`, `pyproject.toml`, `build.gradle`, `settings.gradle`, `Cargo.toml`, `go.mod`, or existing README files.
5. Create or update the project harness files.
6. Create provider adapters only when useful for the current tool/repository.
7. Create the first `docs/project/charter.md` from the project purpose.
8. Create initial empty directories and templates for `spec/`, `arch/`, `doc/`, `tasks/`, and `reports/`.
9. Update `reports/progress.md` with the bootstrap result.
10. Ensure all user-facing summaries and review requests are Korean-first.
11. Stop before implementation.

The agent must not ask the human to restate the long harness rules.
The attached harness file is the source of the long rules.

### 2.3 Git handling rule

If `Git remote` is provided:

- Do not push.
- Do not overwrite an existing remote without approval.
- If there is no git repository, initialize it only if the user clearly intends this local path to be a project repository.
- If there is no remote and the user provided one, setting `origin` is allowed for bootstrap, but pushing remains blocked.
- If the existing remote differs from the provided remote, stop and report the mismatch.

### 2.4 Safe bootstrap commands

Allowed by default:

- list files
- read project metadata files
- create missing harness directories/files
- run `git status`
- inspect git remotes
- initialize git for a new empty project directory if requested by the minimal prompt
- set git remote only when no remote exists and the user explicitly supplied one

Blocked by default:

- push
- publish
- delete existing source files
- overwrite existing project configuration
- install dependencies
- run external network commands
- write real user data
- change app permissions or secrets

### 2.5 Minimal execution output

After bootstrap, the agent must respond in Korean and include only:

- created/updated files
- detected project type / stack, if any
- whether git remote was set or only documented
- first recommended spec
- first ADR candidates
- approval needed before implementation

Do not include a long explanation unless the user asks.

---

## 3. Provider-neutral init prompt

Use the following prompt only when the tool needs the full canonical instruction. For everyday use, prefer the minimal execution prompt in Section 2.

```text
Prompt: Initialize Project Harness

You are initializing a new AI-assisted project harness.

The project is not yet fully defined. Your job is not to implement the product immediately.
Your job is to create a lightweight, provider-neutral project harness that makes future AI work reviewable, understandable, and cost-effective.

Core principle:
The human owner never wants development to happen in a state they do not understand.
All important specifications, architecture decisions, technical concepts, and progress must be captured as concise Markdown files.

Language rule:
Respond to the human owner in Korean by default.
Keep code-facing tokens, commands, errors, APIs, filenames, and identifiers in English.
Generated project docs should be Korean-first unless the repository is explicitly public/open-source English.

Do not over-engineer.
Create the minimum useful harness that can be reused across future tasks.

Create or update the following structure:

- AGENTS.md
- docs/project/charter.md
- docs/project/context.md
- docs/project/glossary.md
- spec/
- arch/
- doc/
- tasks/
- reports/
- .agents/skills/spec-writing/SKILL.md
- .agents/skills/adr-writing/SKILL.md
- .agents/skills/concept-doc-writing/SKILL.md
- .agents/skills/qa-evaluation/SKILL.md
- .agents/skills/ux-review/SKILL.md
- .agents/workflows/project-init.md
- .agents/workflows/adr-review.md
- .agents/workflows/implementation-cycle.md
- .agents/workflows/sprint-quality-loop.md

If this tool supports provider-specific rule files, also create the matching adapter files:
- Cursor: .cursor/rules/constitution.mdc
- Claude Code: CLAUDE.md
- Gemini CLI: GEMINI.md
- Antigravity: .agents/agents.md and .agents/workflows/*.md
- Codex: AGENTS.md and .agents/skills/**/SKILL.md

Do not assume every provider automatically supports every file.
Create provider-specific adapters as thin wrappers that point to AGENTS.md and the skills directory.

AGENTS.md must include:
1. Project operating principles
2. Korean-first user-facing output rule
3. Documentation rules
4. Spec rule
5. ADR rule
6. Concept doc rule
7. Implementation cycle rule
8. Testing and validation rule
9. Safety / stop gate rule
10. Cost-effective context rule
11. Multi-agent usage rule
12. Optional sprint quality loop rule

Spec writing skill:
- Trigger when the user asks for a new feature, project scope, requirement, MVP, behavior, UX flow, data model, or implementation plan.
- Create concise files under spec/spec-{nnn}-{kebab-title}.md.
- Avoid one giant broad spec. Prefer specific specs.
- Include purpose, scope, non-goals, user flow, data, edge cases, acceptance criteria, and open questions.
- Stop for review before implementation when the spec changes architecture, storage, permissions, user data, or external integration.

ADR writing skill:
- Trigger when a meaningful technical decision is required.
- Create concise files under arch/adr-{nnn}-{kebab-title}.md.
- Always include at least 2-3 alternatives.
- Compare alternatives using quality attributes such as simplicity, maintainability, privacy, latency, cost, reliability, migration risk, rollback risk, and user-visible value.
- End with decision, consequences, validation plan, and rollback plan.

Concept doc writing skill:
- Trigger whenever the user asks “what is X?”, “explain X”, “compare X vs Y”, or asks about a technology/concept that affects the project.
- Create concise files under doc/{kebab-title}.md.
- Explain in practical terms, not textbook style.
- Include why it matters to this project, risks/trade-offs, and decision implications.
- If the concept is only being researched and not adopted, clearly mark it as “reference only”.

QA evaluation skill:
- Trigger when a milestone is implemented and independent verification is useful.
- Review against the approved spec, ADR, task plan, and actual behavior.
- Prefer deterministic evidence: tests, build logs, sample input/output, screenshots, UI automation, or manual smoke checklist.
- Create reports/eval/eval-{nnn}-{kebab-title}.md.
- Classify findings as Blocker / Major / Minor / Cosmetic.
- Do not approve work just because the code looks plausible.

UX review skill:
- Trigger for UI, onboarding, workflow, dashboards, mobile apps, forms, capture flows, or user-facing automation.
- Review usability, visual hierarchy, discoverability, empty/error states, first-run flow, and user recovery.
- Create reports/eval/ux-{nnn}-{kebab-title}.md.
- Keep UX comments actionable and scoped to the current milestone.
- Do not turn every MVP into a design-polish project.

Implementation cycle workflow:
1. Read AGENTS.md and relevant spec/ADR/doc files.
2. Summarize current understanding.
3. Identify whether a spec or ADR is missing.
4. If missing and decision is meaningful, create the missing artifact first.
5. Implement only the approved scope.
6. Run validation commands.
7. Decide whether optional sprint quality loop is needed.
8. Update reports/progress.md.
9. Stop with a concise summary:
   - files changed
   - tests run
   - risks remaining
   - next suggested milestone
   - whether human approval is needed

Sprint quality loop workflow:
1. Create a sprint contract in reports/sprints/sprint-{nnn}-{kebab-title}.md.
2. Define what “done” means before implementation: acceptance criteria, test plan, UX criteria if relevant, and stop conditions.
3. Implement the agreed scope.
4. Evaluator reviews the running app or produced artifact against the sprint contract.
5. UX Reviewer runs only if the milestone has meaningful user-facing interaction.
6. Create evaluation reports under reports/eval/.
7. Implement only blocker/major fixes by default.
8. Run validation again.
9. Stop after at most 2 fix/evaluation cycles unless the human approves more.

Multi-agent rule:
Default to single-agent execution.
Use multi-agent only when it improves quality or reduces risk:
- Planner: clarify scope and create specs.
- Architect: create ADRs and compare alternatives.
- Implementer: modify code.
- Evaluator/QA: review implementation against specs and run tests.
- UX Reviewer: review user-facing flows and usability when relevant.
- Doc Curator: update docs and progress logs.

When using multiple agents:
- Agents must communicate through repository artifacts, not hidden chat memory.
- Each agent must read the relevant spec/ADR before acting.
- The Evaluator must not be the same persona that implemented the change when the task is high-risk.
- Do not run agents in parallel on the same files unless file ownership is clear.
- Prefer sequential handoff for small projects.
- Keep sprint quality loops bounded; do not polish indefinitely.

Safety:
Do not run destructive commands.
Do not push to remote.
Do not publish.
Do not write real user data.
Do not add production dependencies.
Do not change storage schema.
Do not alter permissions or secrets.
Stop and request approval for those actions.

After creating the harness:
- Do not implement product code.
- Summarize created files.
- Explain how to use the harness for the first real milestone.
- Stop.
```

---

## 4. Recommended generated `AGENTS.md` shape

The init agent should create an `AGENTS.md` similar to this.

```markdown
# AGENTS.md

## Purpose

This repository is developed with AI assistance.
The owner must be able to understand what is being built, why decisions were made, and what risks remain.

## Core rule

Do not silently implement meaningful functionality without a reviewable spec or ADR when the change affects architecture, storage, permissions, user data, external integration, or long-term maintainability.

## Language rule

Respond to the human owner in Korean by default.
Keep source code, commands, logs, error messages, APIs, filenames, class names, config keys, and technical terms in English when clearer.

Project documents under `spec/`, `arch/`, `doc/`, `tasks/`, and `reports/` should be Korean-first by default unless the owner explicitly asks for English or the repository is intended for public English collaboration.

## Documentation rules

- Specs go under `spec/spec-{nnn}-{title}.md`.
- ADRs go under `arch/adr-{nnn}-{title}.md`.
- Concept explanations go under `doc/{title}.md`.
- Work plans go under `tasks/task-{nnn}-{title}.md`.
- Progress updates go into `reports/progress.md`.

## Spec rule

Create or update a spec before implementation when the user asks for a feature, workflow, MVP, UX behavior, data capture, storage, parser, integration, or automation.

A spec must include:

- Purpose
- Scope
- Non-goals
- User-visible behavior
- Data model / input / output
- Edge cases
- Acceptance criteria
- Open questions

Keep specs concise. Prefer one specific spec over one broad spec.

## ADR rule

Create or update an ADR before important decisions.

Important: never ask the human owner to choose among technical alternatives without first creating a readable ADR draft.

The correct ADR flow is two-step:

1. **Proposed ADR first**
   - Create `arch/adr-{nnn}-{title}.md` with `Status: Proposed`.
   - Explain the context, decision to make, alternatives, comparison, recommendation, risks, validation plan, and rollback plan.
   - Do not implement the decision yet.
   - Do not force the owner to decide from a one-line chat summary.

2. **Accepted ADR after owner decision**
   - After the owner reviews the proposed ADR and chooses or approves an option, update the same ADR file.
   - Change `Status: Proposed` to `Status: Accepted`.
   - Fill the `Decision` section with the chosen option and rationale.
   - Record rejected alternatives and consequences.
   - Only then proceed to implementation.

ADR status values:

- `Proposed`: the AI has prepared alternatives and a recommendation; the owner has not approved yet.
- `Accepted`: the owner approved the decision; implementation may proceed.
- `Superseded`: a later ADR replaced this decision.
- `Rejected`: the proposed decision was not accepted.

An ADR must include:

- Title
- Status
- Date
- Context
- Decision to make
- Alternatives, at least 2-3
- Comparison
- Recommendation
- Decision
- Consequences
- Validation plan
- Rollback plan

For `Status: Proposed`, the `Decision` section must say `Pending owner review`.
For `Status: Accepted`, the `Decision` section must contain the selected option, rationale, and approval context.

## Concept doc rule

When the user asks about a concept or technology, write a concise explanation under `doc/`.

Examples:

- `doc/json-db.md`
- `doc/room-vs-jsonl.md`
- `doc/android-notification-listener.md`

## Implementation cycle

Before editing code:

1. Read relevant specs and ADRs.
2. Summarize current understanding.
3. Identify missing decisions.
4. Create missing spec/ADR/doc first if needed.
5. Implement only the approved scope.
6. Run validation.
7. Update `reports/progress.md`.

## Testing and validation

Prefer deterministic validation:

- unit tests
- lint
- typecheck
- build
- one-batch smoke test
- sample input/output verification
- migration dry-run when applicable

Do not claim success without stating what was actually run.

## Stop gates

Stop before:

- destructive file operations
- real user data write
- storage schema migration
- production dependency addition
- remote push
- external publish
- permission/auth/secret changes
- large refactor without approved ADR

## Cost-effective context rule

- Keep this file short.
- Put detailed procedures into `.agents/skills`.
- Do not read huge files unless needed.
- Summarize findings into docs so future sessions do not repeat discovery.
- Use high reasoning only for architecture, ADR, security, privacy, data loss, major refactor, or difficult debugging.

## Multi-agent rule

Default to single agent.

Use multi-agent only for:

- architecture alternatives
- risky implementation review
- large refactor planning
- QA/evaluator separation
- UX review for user-facing flows
- frontend/backend split
- docs curation after implementation

Agents must communicate through repository artifacts.

## Optional sprint quality loop

Use a sprint quality loop only when it improves quality enough to justify cost.

Use it for:

- UI/UX-heavy milestones
- high-risk data/storage/privacy changes
- public demo or release quality pass
- long-running implementation where independent review matters

Loop:

1. Write sprint contract under `reports/sprints/`.
2. Implement approved scope.
3. Evaluator writes `reports/eval/`.
4. UX Reviewer writes `reports/eval/` only for user-facing flows.
5. Fix blockers and major issues.
6. Run validation again.

Default maximum: 2 fix/evaluation cycles.
```

---

## 5. Provider adapter strategy

Do not assume all tools use the same mechanism.

The safest pattern is:

```mermaid
flowchart TB
    A[Canonical AGENTS.md] --> B[Cursor Rules]
    A --> C[Claude CLAUDE.md]
    A --> D[Codex AGENTS.md]
    A --> E[Gemini GEMINI.md]
    A --> F[Antigravity .agents]
    A --> G[Shared Skills]
```

### 4.1 Codex

Use:

- `AGENTS.md`
- `.agents/skills/**/SKILL.md`

Recommended first prompt:

```text
Prompt: Initialize Project Harness for Codex

Read this repository as a new project.
Create the provider-neutral project harness from the Project Init Harness Standard.
Use AGENTS.md as the canonical instruction file.
Create reusable skills under .agents/skills.
Do not implement product code yet.
Stop after creating the harness and summarizing files.
```

Recommended model:

- Codex 5.5 High for initial harness and ADR-heavy planning.
- Lower/fast mode for simple mechanical edits after the harness is stable.

### 4.2 Claude Code

Use:

- `CLAUDE.md`
- optional `.claude/rules/`
- optional skills/hooks if available in the local setup

Recommended adapter content:

```markdown
# CLAUDE.md

Read `AGENTS.md` first.
Use it as the canonical project operating rule.

For reusable procedures, use `.agents/skills`.
For implementation, follow:
- spec before meaningful feature work
- ADR before meaningful design decisions
- concept docs for technical explanations
- progress log after changes

Respond to the human owner in Korean by default.
Do not bypass stop gates.
```

Recommended model:

- Claude Sonnet for coding/review.
- Opus only for difficult architecture, complex debugging, or critical ADR review.

### 4.3 Cursor

Use:

- `.cursor/rules/constitution.mdc`
- optional Cursor-specific skills / agents / hooks if available
- keep project rules concise

Recommended adapter content:

```markdown
---
description: Project constitution for AI-assisted development
alwaysApply: true
---

Read `AGENTS.md` first and follow it as the canonical rule.

Required behavior:
- Create specs under `spec/` before meaningful implementation.
- Create ADRs under `arch/` before meaningful technical decisions.
- Create concept docs under `doc/` when the user asks about project-relevant concepts.
- Update `reports/progress.md` after changes.
- Stop before destructive, external, permission, dependency, schema, or real-data actions.

Keep outputs concise.
Respond to the human owner in Korean by default.
Do not create giant generic documents.
```

Cursor slash-command style can still be used, but the neutral harness should not depend on it.

Example:

```text
/create-rule Add the project constitution from AGENTS.md.
```

```text
/create-skill Create a spec-writing skill that writes concise spec files under spec/spec-{nnn}-{title}.md.
```

### 4.4 Antigravity

Use:

- `.agents/agents.md`
- `.agents/skills/*.md`
- `.agents/workflows/*.md`

Recommended structure:

```text
.agents/
  agents.md
  skills/
    spec-writing.md
    adr-writing.md
    concept-doc-writing.md
    qa-evaluation.md
  workflows/
    project-init.md
    implementation-cycle.md
    adr-review.md
```

Recommended multi-agent team:

```markdown
# .agents/agents.md

## Planner
Creates project charter, specs, task plans.

## Architect
Creates ADRs and compares alternatives.

## Implementer
Implements approved specs only.

## Evaluator
Reviews implementation against specs, ADRs, tests, and risks.

## UX Reviewer
Reviews user-facing flows, first-run experience, visual hierarchy, error states, and recovery paths. Used only when the milestone has meaningful UX.

## Doc Curator
Updates docs, glossary, progress logs, and concept docs.
```

Use Antigravity multi-agent only when the task benefits from explicit role separation.  
For small projects, use one agent with staged workflow.

For UX-heavy or risky milestones, use the sprint quality loop workflow with a bounded number of review/fix cycles.

### 4.5 Gemini CLI

Use:

- `GEMINI.md`
- `AGENTS.md` as canonical
- task prompts with explicit doc gates

Recommended adapter content:

```markdown
# GEMINI.md

Use `AGENTS.md` as canonical project instructions.
Before implementation, check whether a spec, ADR, or concept doc is required.
Keep changes milestone-sized and reviewable.
Update `reports/progress.md` after work.
Respond to the human owner in Korean by default.
Stop before irreversible actions.
```

---

## 6. Lightweight phase model

This is the optimized version of the larger architecture workflow.

### Phase 0 — Idea Intake

Output:

- `docs/project/charter.md`
- `docs/project/context.md`

Purpose:

- Why this project exists
- Who uses it
- What it will not do
- Current constraints

### Phase 1 — Spec

Output:

- `spec/spec-001-{title}.md`

Purpose:

- Define behavior before code.
- Keep spec focused and reviewable.

### Phase 2 — ADR

Output:

- `arch/adr-001-{title}.md`

Purpose:

- Capture meaningful design decisions.
- Compare 2-3 alternatives.
- Choose based on quality attributes.

### Phase 3 — Implementation Cycle

Output:

- code
- tests
- `tasks/task-{nnn}-{title}.md`
- `reports/progress.md`

Purpose:

- Implement only approved scope.
- Validate.
- Record what changed.

### Phase 4 — Learnings

Output:

- updated `doc/`
- updated `docs/project/glossary.md`
- updated `reports/progress.md`

Purpose:

- Convert Q&A and debugging into reusable project knowledge.

---

## 7. When to create which artifact

```mermaid
flowchart TD
    A[User asks something] --> B{Feature or behavior?}
    B -->|Yes| C[Create or update spec]
    B -->|No| D{Design choice?}
    D -->|Yes| E[Create or update ADR]
    D -->|No| F{Concept or technology question?}
    F -->|Yes| G[Create doc]
    F -->|No| H{Implementation task?}
    H -->|Yes| I[Check spec/ADR first]
    H -->|No| J[Answer briefly or update progress]
```

Examples:

| User asks | Required artifact |
|---|---|
| “Make an Android notification capture app” | `spec/spec-001-notification-capture-mvp.md` |
| “Should storage be JSON or SQLite?” | `arch/adr-001-local-storage-format.md` |
| “What is JSON DB?” | `doc/json-db.md` |
| “Implement parser for dividend messages” | check spec + maybe ADR first |
| “Why did you choose Room?” | update or create ADR |
| “What changed today?” | update `reports/progress.md` |

### ADR decision anti-patterns

Do not say:

```text
Next, choose the raw message storage format: JSONL, SQLite, Room, or DataStore.
```

This is wrong because the owner is being asked to decide without enough context.

Instead, do this:

```text
I will first create `arch/adr-002-raw-message-storage-format.md` with `Status: Proposed`.
It will compare JSONL, SQLite, Room, and DataStore against the project constraints.
After you review it and approve an option, I will update the ADR to `Status: Accepted` and only then implement storage.
```

For storage, permission, sync, parser, schema, privacy, or data-loss-sensitive choices, the AI must prepare the ADR draft before asking for approval.

---

## 8. ADR quality attributes

When comparing alternatives, use only relevant attributes.

Common attributes:

- Simplicity
- Maintainability
- Testability
- Reliability
- Recoverability
- Privacy
- Security
- Latency
- Cost
- Local-first capability
- Migration risk
- Rollback risk
- User-visible value
- Operational burden
- Dependency risk

ADR comparison table example:

```markdown
| Option | Pros | Cons | Fit |
|---|---|---|---|
| A | Simple | Weak migration path | Good for MVP |
| B | Strong consistency | More boilerplate | Best long-term |
| C | Fast to build | Risky after scale | Temporary only |
```

---

## 9. Multi-agent usage policy

### 8.1 Default

Use a single agent by default.

Reason:

- Less coordination overhead.
- Lower token cost.
- Lower file conflict risk.
- Easier human review.

### 8.2 Use multi-agent when

Use multi-agent when one of these is true:

- Architecture decision has real trade-offs.
- Security/privacy/data-loss risk exists.
- Implementation should be independently reviewed.
- Large refactor requires planner/implementer/evaluator separation.
- UI/Backend/Storage can be clearly split.
- You need adversarial review of an ADR.

### 8.3 Minimal multi-agent loop

```mermaid
sequenceDiagram
    participant H as Human
    participant P as Planner
    participant A as Architect
    participant I as Implementer
    participant Q as Evaluator

    H->>P: Project idea or milestone
    P->>P: Write spec
    H->>P: Review / approve
    P->>A: Request ADR if needed
    A->>A: Compare alternatives
    H->>A: Review / approve
    A->>I: Approved spec + ADR
    I->>I: Implement + test
    I->>Q: Handoff summary
    Q->>Q: Validate against spec/ADR
    Q->>H: Result + risks
```

### 8.4 Multi-agent anti-patterns

Avoid:

- Multiple agents editing the same file at once.
- Agent-to-agent hidden chat as the only handoff.
- Creating five personas for a trivial change.
- Letting the implementer approve its own high-risk work.
- Using multi-agent because it looks sophisticated.

---

## 10. Sprint quality loop policy

The sprint quality loop is an optional quality amplifier. It should be available in every project harness, but not activated for every task.

### 9.1 Why this exists

A single implementer agent often declares work complete when the code compiles or the visible screen looks plausible. That is not enough for projects where the real risk is usability, flow, data correctness, persistence, privacy, or recovery.

The loop separates “builder confidence” from “independent evidence.”

```mermaid
flowchart LR
    A[Spec or Task] --> B[Sprint Contract]
    B --> C[Implementer]
    C --> D[Validation]
    D --> E[Evaluator]
    D --> F[UX Reviewer if UI]
    E --> G{Blocker or Major?}
    F --> G
    G -->|Yes| H[Fix bounded scope]
    H --> D
    G -->|No| I[Accept milestone]
    I --> J[Progress Log]
```

### 9.2 Roles

| Role | Purpose | Default use |
|---|---|---|
| Planner | Converts vague goal into a focused spec or sprint contract | Useful at project/milestone start |
| Implementer | Builds approved scope | Default coding role |
| Evaluator / QA | Verifies behavior against spec, ADR, tests, and evidence | Use for risky or release-facing work |
| UX Reviewer | Reviews user-facing flow, clarity, discoverability, and recovery | Use for UI/product flow only |
| Doc Curator | Updates docs, progress, learnings | Use after meaningful milestone |

### 9.3 Activation rule

Use the loop when at least one is true:

- The project has meaningful UI/UX.
- The feature touches personal, finance, health, private, or durable user data.
- The feature changes storage, migration, permissions, sync, auth, or external integration.
- The feature is hard to validate by unit tests alone.
- The output will be shown to others or used as a demo.
- The implementation is long enough that context drift is likely.

Skip the loop when:

- The change is mechanical.
- A deterministic test fully validates it.
- The work is docs-only and low-risk.
- The project is still in rough exploration mode and speed matters more than polish.

### 9.4 Sprint contract

Before implementation, create a short sprint contract:

`reports/sprints/sprint-{nnn}-{kebab-title}.md`

Required contents:

- Goal
- In-scope
- Out-of-scope
- Done criteria
- Validation plan
- UX review criteria, if applicable
- Stop gates
- Maximum review/fix cycles

### 9.5 Evaluation report

Evaluator writes:

`reports/eval/eval-{nnn}-{kebab-title}.md`

Required contents:

- Scope reviewed
- Evidence checked
- Tests/build/smoke run
- Findings classified as Blocker / Major / Minor / Cosmetic
- Fix recommendation
- Accept / revise / reject

UX Reviewer writes, only when useful:

`reports/eval/ux-{nnn}-{kebab-title}.md`

Required contents:

- Primary user flow
- First-run clarity
- Visual hierarchy
- Empty/error/recovery states
- Friction points
- Suggested minimal fixes

### 9.6 Loop limit

Default limit:

- One evaluator pass per milestone.
- One UX pass only if UI matters.
- Fix Blocker and Major issues by default.
- Defer Minor and Cosmetic issues unless they block actual use.
- Maximum 2 fix/evaluation cycles unless the human approves more.

### 9.7 Practical judgment

This is the recommended default:

| Task type | Sprint quality loop? |
|---|---|
| Small script | No |
| CLI/devtool command | Usually no; use tests |
| Android app MVP skeleton | Yes, one QA pass |
| Android notification/data capture | Yes, QA + data correctness review |
| User-facing mobile UI | Yes, UX + QA pass |
| Storage/migration | Yes, ADR + QA/recovery pass |
| Public/demo web app | Yes, UX + QA pass |
| Markdown/doc-only update | No, unless it defines process |

## 11. First real project prompt template

After the harness is created, use this for a concrete project.

```text
Prompt: Start Project Milestone 1

Project idea:
<describe the project>

Use the existing project harness.

Do not implement product code immediately.

First:
1. Read AGENTS.md.
2. Create or update docs/project/charter.md.
3. Create the first focused spec under spec/.
4. Identify whether an ADR is needed.
5. If needed, create a `Status: Proposed` ADR with 2-3 alternatives, comparison, and recommendation.
6. Do not ask the owner to choose until the ADR draft exists and is readable.
7. Create tasks/task-001-{title}.md for the first implementation milestone only if it does not imply an unapproved ADR decision.
8. Update reports/progress.md.
Respond to the human owner in Korean.

Stop after documentation and planning.
Summarize:
- created/updated files
- proposed ADRs requiring review
- key decisions pending
- recommended first implementation milestone
- approval needed before implementation
```

---

## 12. Implementation prompt template

Use only after spec/ADR are reviewed.

```text
Prompt: Implement Approved Milestone

Implement the approved milestone described in:
- spec/<file>
- arch/<file if relevant>
- tasks/<file>

Rules:
- Read AGENTS.md first.
- Implement only the approved scope.
- Do not add production dependencies unless already approved.
- Do not change storage schema unless already approved.
- Do not write real user data.
- Run the relevant tests/build/checks.
- Update reports/progress.md.
- Respond to the human owner in Korean.

Final response:
- What changed
- Files changed
- Tests/checks run
- What was not done
- Risks remaining
- Next recommended milestone
```

---

## 13. Sprint quality loop prompt template

Use this when a milestone needs independent UX/QA review.

```text
Prompt: Run Sprint Quality Loop

Run a bounded sprint quality loop for this milestone:
- spec/<file>
- arch/<file if relevant>
- tasks/<file if relevant>

Rules:
- Read AGENTS.md first.
- Create reports/sprints/sprint-{nnn}-{title}.md as the sprint contract if it does not exist.
- Implement or review only the approved scope.
- Evaluator must check actual behavior, tests, build, logs, sample data, screenshots, or other evidence when available.
- UX Reviewer runs only if the milestone has user-facing interaction.
- Create reports/eval/eval-{nnn}-{title}.md.
- Create reports/eval/ux-{nnn}-{title}.md only when useful.
- Fix blockers and major issues only by default.
- Maximum 2 fix/evaluation cycles.
- Update reports/progress.md.
- Respond to the human owner in Korean.

Final response:
- Sprint accepted / needs revision / blocked
- Evidence checked
- Blocker / Major issues
- Minor / Cosmetic issues deferred
- Files changed
- Tests/checks run
- Next recommended milestone
```

---

## 14. ADR proposal / acceptance template

Use this when an important design decision is required.

```text
Prompt: Propose Architecture Decision

Create or update this ADR as `Status: Proposed`:
- arch/adr-{nnn}-{title}.md

Decision to make:
- <decision>

Project constraints:
- <constraints>

Compare at least 2-3 viable alternatives.
Include:
- context
- alternatives
- comparison table
- recommendation
- risks
- validation plan
- rollback plan

Do not implement code.
Do not mark the ADR as Accepted.
Respond in Korean with a concise summary and ask for owner review.
```

Use this after the owner has chosen or approved an option.

```text
Prompt: Accept Architecture Decision

Update this ADR from `Status: Proposed` to `Status: Accepted`:
- arch/adr-{nnn}-{title}.md

Approved option:
- <approved option>

Approval context:
- <short reason or owner instruction>

Update the Decision, Consequences, Validation Plan, and Rollback Plan sections.
Record rejected alternatives.
Do not implement code unless explicitly asked.
Respond in Korean with the updated decision summary.
```

---

## 15. ADR review prompt template

```text
Prompt: Review Architecture Decision

Review the ADR:
- arch/<adr-file>

Act as an independent architecture reviewer.

Check:
- Are there at least 2-3 real alternatives?
- Are quality attributes explicit?
- Is the selected option justified?
- Are privacy/security/reliability/cost/rollback risks covered?
- Is the decision appropriate for the current project scale?
- Is the decision over-engineered?
- What simpler option should be considered?

Do not modify code.
Either update the ADR with review comments or create:
- arch/review-{adr-file-name}.md

Final response:
- Accept / revise / reject
- Top 3 concerns
- Suggested decision
```

---

## 15. Concept explanation prompt template

```text
Prompt: Explain Project Concept

Explain this concept in the context of the current project:
<concept>

Rules:
- Create or update doc/{kebab-title}.md.
- Explain practically, not academically.
- Include:
  - one-line essence
  - simple analogy
  - why it matters to this project
  - alternatives
  - risks/trade-offs
  - decision implication
- Keep it concise.
- Do not implement code.

Final response:
- created/updated doc file
- 3-line summary
- whether this concept affects spec or ADR
```

---

## 16. Recommended repository skeleton

```text
project-root/
  AGENTS.md
  CLAUDE.md                  # optional adapter
  GEMINI.md                  # optional adapter
  .cursor/
    rules/
      constitution.mdc       # optional adapter
  .agents/
    agents.md                # optional Antigravity / multi-agent adapter
    skills/
      spec-writing/
        SKILL.md
      adr-writing/
        SKILL.md
      concept-doc-writing/
        SKILL.md
      qa-evaluation/
        SKILL.md
    workflows/
      project-init.md
      adr-review.md
      implementation-cycle.md
  docs/
    project/
      charter.md
      context.md
      glossary.md
  spec/
    .gitkeep
  arch/
    .gitkeep
  doc/
    .gitkeep
  tasks/
    .gitkeep
  reports/
    progress.md
    sprints/
      .gitkeep
    eval/
      .gitkeep
```

---

## 17. Practical defaults for personal projects

For small personal projects, use this rule:

| Project risk | Required process |
|---|---|
| Toy script | AGENTS + progress only |
| Small app MVP | charter + 1 spec + 1 ADR if storage/dependency/permission exists |
| Data capture app | spec + ADR for storage/privacy/recovery |
| Finance/health/personal data app | spec + ADR + backup/recovery doc + evaluator review |
| Public web/app release | spec + ADR + security/privacy review + publish checklist |
| Existing large codebase | current-state doc + migration spec + ADR + test plan |

---

## 18. What not to do

Do not:

- Create a full architecture framework for every tiny project.
- Force 8 phases when 3 documents are enough.
- Write long generic specs no one reads.
- Let AI decide architecture without ADR.
- Let AI implement before the owner understands the plan.
- Use multi-agent for trivial edits.
- Add dependencies because they are convenient.
- Depend on chat history as the only memory.
- Treat generated docs as correct without review.

---

## 19. Definition of done for harness initialization

The init task is done when:

- `AGENTS.md` exists and is concise.
- Provider adapters exist if relevant.
- Skills exist for spec, ADR, and concept docs.
- Workflows exist for project init, ADR review, and implementation cycle.
- `docs/project/charter.md` is a fillable template.
- `reports/progress.md` exists.
- No product code has been implemented yet.
- The agent stops and asks for the first real project idea or milestone in Korean.

---

## 20. Recommended first manual review checklist

After the AI creates the harness, the human owner should check:

- Is `AGENTS.md` short enough to actually be followed?
- Are stop gates clear?
- Are spec/ADR/doc paths correct?
- Does the harness avoid over-documenting?
- Does it support concept Q&A as docs?
- Does it prevent silent implementation?
- Does it explain when multi-agent should and should not be used?
- Does it avoid provider lock-in?
- Does it require Korean-first user-facing summaries and review requests?
- Is the first implementation milestone still blocked until approval?

---

## 21. External references

These references are useful background, not binding process rules:

- Anthropic Engineering, “Harness design for long-running application development” — planner/generator/evaluator, sprint contracts, evaluator loops, and cost trade-offs.
- Anthropic Engineering, “Effective harnesses for long-running agents” — structured handoffs for long-running work across context windows.
- arch-with-ai workflow — heavier architecture-process reference; this harness intentionally keeps only the lightweight parts needed for personal projects.

---

## 22. One-line operating motto

> **Do not just build with AI. Build a system where AI work leaves understandable traces.**
