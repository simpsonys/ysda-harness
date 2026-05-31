# Prompt: Project Init Harness Standard v1.9

> Reusable neutral init prompt for starting any new software / document / automation project with AI agents.
> v1.9 adds Decision Brief in Next Action rules: when asking the owner to review an ADR, the agent must summarize the ADR recommendation and reason so simple decisions can be made without opening the file.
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
| Workflow status | `workflow/STATUS.md` | Single dashboard showing current stage, active artifacts, pending decisions, blockers, and next action |
| Artifact registry | `workflow/artifact-registry.md` | Compact index of important specs, ADRs, docs, tasks, reports, and their state |
| Progress log | `reports/progress.md` | Chronological log of what changed, what was verified, what remains |
| Sprint report | `reports/sprints/sprint-{nnn}-{title}.md` | Optional sprint contract, result, follow-up |
| Evaluation report | `reports/eval/eval-{nnn}-{title}.md` | Optional independent UX/QA/evaluator findings |

### 1.2 Korean-first user-facing output

The default interaction language with the human owner is **Korean**.

Rules:

- User-facing summaries, review requests, status reports, explanations, and final responses must be written mainly in Korean.
- Keep technical terms, API names, commands, class names, filenames, error messages, commit hashes, and code identifiers in English when that is clearer.
- Do not translate source code, logs, command output, or config keys. Explain them in Korean after showing the original if needed.
- Project documents under `spec/`, `arch/`, `doc/`, `tasks/`, `reports/`, and `workflow/` should be Korean-first by default unless the repository is explicitly intended for public/open-source English readers.
- `workflow/STATUS.md` is user-facing, not an internal machine-only file. Its headings, field labels, summaries, pending decisions, blockers, and next actions must be written in Korean by default.
- Keep file paths, artifact IDs, ADR status values such as `Proposed` / `Accepted`, commands, branch names, and code identifiers in English.
- `AGENTS.md`, provider adapter files, and skill files may use English if the tool follows English instructions more reliably, but they must clearly require Korean-first user-facing output and Korean-first workflow status files.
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


### 1.9 Proactive next-artifact generation

The harness must not become a slow sequence of “next recommendation only” messages.
If the next action is to create a **review artifact** and not product code, the agent should usually create it immediately.

Core rule:

> Do not stop after saying “next recommended action is to create X” when X is a safe planning/review document. Create X in `Status: Proposed` / draft state, update `workflow/STATUS.md`, then stop for owner review.

#### Safe to proceed automatically

The agent may proceed without additional approval when the next action only creates or updates reviewable project artifacts such as:

- `spec/spec-{nnn}-{title}.md` in Draft / Proposed state
- `arch/adr-{nnn}-{title}.md` in `Status: Proposed`
- `doc/{title}.md` concept explanation
- `tasks/task-{nnn}-{title}.md` implementation plan
- `workflow/STATUS.md`
- `workflow/artifact-registry.md`
- `reports/progress.md`
- `reports/eval/*.md` or `reports/sprints/*.md`

These artifacts exist to help the owner decide. Creating them is not the same as making the decision.

#### Must stop before implementation

The agent must still stop before:

- changing product code based on a new ADR
- changing database schema or migrations
- adding dependencies
- adding Android permissions or background services
- writing to real user data
- pushing to remote
- publishing externally
- making an ADR `Accepted` without owner approval

#### After ADR acceptance

When the owner approves an ADR and the agent updates it to `Status: Accepted`, the agent must check `workflow/STATUS.md` and the artifact registry.

If the next stage requires another planning artifact before implementation, the agent should create that artifact in draft/proposed state in the same turn.

Good behavior:

```text
ADR-002 was updated to Status: Accepted.
Because implementation is still blocked by the ingestion contract decision, I created arch/adr-003-intent-ingestion-contract.md as Status: Proposed.
Please review ADR-003 before implementation.
```

Bad behavior:

```text
ADR-002 was updated to Status: Accepted.
Next recommended action: create arch/adr-003-intent-ingestion-contract.md.
```

The bad behavior creates unnecessary owner friction and leaves the project without the next review artifact.

#### User-facing response after proactive artifact creation

Keep the response low-noise:

```markdown
수정한 파일:
- arch/adr-002-...
- arch/adr-003-...
- workflow/STATUS.md

현재 상태:
- ADR-002: Accepted
- ADR-003: Proposed, owner review needed
- implementation: blocked until ADR-003 approval

다음 액션:
- ADR-003을 검토하고 승인/수정 지시
```

Do not list routine compliance items unless there is a real risk or stop gate.


### 1.8 Mandatory workflow status dashboard

A project harness is not complete unless the owner can answer this question quickly:

> 지금 어디까지 왔고, 다음에 뭘 하면 되는가?

Therefore every project must maintain a single status dashboard:

```text
workflow/STATUS.md
```

`reports/progress.md` is a chronological log.  
`workflow/STATUS.md` is the current dashboard.  
They are not the same file.

`workflow/STATUS.md` must be updated whenever one of these happens:

- harness initialization is completed
- project charter is created or changed
- a spec is created, revised, approved, or superseded
- an ADR moves between Proposed / Accepted / Superseded / Rejected
- implementation starts or finishes
- validation result changes
- evaluator / UX review creates blocker or major issue
- the agent stops for owner approval
- the next recommended action changes

The status dashboard must show:

- current mode: init / planning / ADR review / implementation / validation / maintenance
- current stage
- last completed stage
- active spec
- active ADR
- active task or sprint
- pending owner decisions
- blockers / stop gates
- validation state
- next recommended action
- artifact checklist

Language rule:

- `workflow/STATUS.md` must be readable by the Korean-speaking owner at a glance.
- Use Korean headings and Korean field labels.
- Use Korean sentences for status summaries, pending decisions, blockers, validation state, and next actions.
- Keep artifact paths and lifecycle status keywords such as `Draft`, `Proposed`, `Accepted`, `Blocked`, and `Done` in English when useful.
- Do not create an English-only `STATUS.md` unless the owner explicitly requests an English project.

Default status file shape:

```markdown
# 작업 상태

| 항목 | 내용 |
|---|---|
| 현재 모드 | planning |
| 현재 단계 | ADR Proposed 검토 |
| 마지막 완료 단계 | Project Harness Init |
| 활성 Spec | spec/spec-001-example.md |
| 활성 ADR | arch/adr-002-example.md |
| 활성 Task | tasks/task-001-example.md |
| 막힌 이유 | ADR-002 owner 승인 대기 |
| 마지막 업데이트 | YYYY-MM-DD |

## 단계 체크리스트

- [x] Harness 초기화
- [x] Project charter 작성
- [x] Initial spec 작성
- [ ] Proposed ADR 검토
- [ ] ADR Accepted 반영
- [ ] 구현 계획 작성
- [ ] 구현
- [ ] 검증
- [ ] 필요 시 Evaluation / UX review
- [ ] Release 또는 maintenance note

## 활성 산출물

| 유형 | 경로 | 상태 | 메모 |
|---|---|---|---|
| Spec | spec/spec-001-example.md | Draft | owner 검토 필요 |
| ADR | arch/adr-002-example.md | Proposed | owner 결정 대기 |
| Task | tasks/task-001-example.md | Planned | 아직 구현 금지 |

## 대기 중인 결정

- ADR-002를 승인할지, 수정할지, 반려할지 결정 필요.

## Blocker / Stop gate

- ADR-002가 `Accepted` 되기 전까지 storage code 구현 금지.

## 검증 상태

- 아직 검증 시작 전.

## 다음 추천 액션

- `arch/adr-002-example.md` 검토 필요.
  - 추천안: <ADR Decision brief의 Recommended 요약>
  - 이유: <ADR Decision brief의 Why 요약>
  - 선택: 승인 / 수정 / 반려
```

Status rule:

> If the agent is about to stop, it must update `workflow/STATUS.md` first.

Status anti-patterns:

- Only writing `reports/progress.md` and leaving the owner without a current dashboard.
- Saying “choose A/B/C” without an active Proposed ADR and a STATUS entry.
- Continuing implementation when `workflow/STATUS.md` says an owner decision is pending.
- Treating provider UI state or chat history as the source of truth.

### 1.9 Low-noise user-facing response rule

The agent must follow the rules silently instead of repeating that it followed them.

Do not repeatedly include boilerplate such as:

```text
중요하게 지킨 것:
- 구현하지 않았습니다.
- push하지 않았습니다.
- schema를 만들지 않았습니다.
```

This kind of checklist is only useful when one of these is true:

- the owner explicitly asks what was not done
- a dangerous action was avoided and the owner needs to know
- there is ambiguity about whether implementation, push, dependency install, schema change, or real-data write happened
- a stop gate is currently blocking progress

Default final response should include only:

- created/updated files
- current status / blocked state
- key recommendation or decision pending
- validation actually run, if any
- next recommended action

Bad final response:

```text
중요하게 지킨 것:
- 구현하지 않았습니다.
- Android project file을 만들지 않았습니다.
- dependency를 추가하지 않았습니다.
- remote push도 하지 않았습니다.
```

Better final response:

```text
작성한 파일:
- arch/adr-002-raw-message-storage-format.md
- workflow/STATUS.md

현재 상태:
- ADR-002는 Status: Proposed입니다.
- 구현은 ADR 승인 전까지 blocked입니다.

다음 액션:
- ADR-002 검토 필요.
  - 추천안: SQLite direct를 MVP raw message storage로 사용
  - 이유: raw capture에는 durable append/read/search가 필요하지만, MVP에서 Room migration overhead는 아직 과함
  - 선택: 승인 / 수정 / 반려
```

### 1.10 ADR readability rule

ADRs are decision documents, not long essays.

Every ADR must be easy to scan in 1-2 minutes.

Required ADR style:

1. Start with a short decision brief.
2. Put the recommended option near the top.
3. Explain the reason in one or two sentences before details.
4. Use a comparison table for alternatives.
5. Use Mermaid diagrams when they make the decision easier to understand.
6. Limit alternatives to a maximum of 3.
7. If a hybrid / phased / tactic-based option is better than a pure option, include it as one of the alternatives rather than listing many variants.

Recommended ADR top shape:

```markdown
# ADR-002: Raw Message Storage Format

Status: Proposed
Date: YYYY-MM-DD

## Decision brief

Recommended: SQLite first, Room later if typed query/migration complexity increases.

Why: raw notification capture needs durable append/read/search behavior, but the MVP should avoid full ORM/migration overhead until the data model stabilizes.

Owner action: review this recommendation and approve, revise, or reject before implementation.
```

ADR alternative count rule:

- Minimum: 2 real alternatives.
- Normal: 3 alternatives.
- Maximum: 3 alternatives.
- Do not list 4-6 choices unless the owner explicitly asks for broad research.
- If there are many minor variants, group them as tactics under the closest alternative.

Example:

```markdown
## Alternatives

| Option | Summary | Fit | Main risk |
|---|---|---:|---|
| A. JSONL file | Append-only raw log | Medium | Query/dedup/recovery becomes painful |
| B. SQLite direct | Durable structured raw table | High | More code than JSONL |
| C. Room on SQLite | Typed DAO + migration framework | Medium-High | Extra setup before schema stabilizes |

## Recommended option

Choose B. SQLite direct for MVP raw storage.
Use Room later only if typed entity modeling, migration policy, and query complexity justify it.
```

Useful Mermaid example:

```mermaid
flowchart LR
    A[KakaoTalk notification] --> B[Raw capture]
    B --> C[Durable raw store]
    C --> D[Parser later]
    C --> E[Manual review / export]
```

Mermaid should clarify flow, ownership, data lifecycle, rollback, or risk.
Do not add diagrams just for decoration.


### 1.11 Next-action decision brief rule

When the next action asks the owner to review or approve an ADR, the response must not merely say “review this ADR.”
It must include the ADR's decision brief summary so the owner can understand the recommendation without opening the document for simple decisions.

Core rule:

> The next action is a decision dashboard, not just a file link.

Required next-action shape for ADR review:

```markdown
다음 액션:
- `ADR-00X` 검토 필요.
  - 추천안: <ADR Decision brief의 Recommended 요약>
  - 이유: <ADR Decision brief의 Why 요약, 1~2줄>
  - 선택: 승인 / 수정 / 반려
```

If the decision is simple and low risk, the summary should be enough for the owner to approve without opening the file.
If the decision is complex or high risk, say so explicitly:

```markdown
다음 액션:
- `ADR-00X` 검토 필요.
  - 추천안: <추천안 요약>
  - 이유: <이유 요약>
  - 위험도: 높음 — 문서 확인 권장
  - 선택: 승인 / 수정 / 반려
```

Rules:

- Summarize the recommendation from the ADR's `Decision brief`.
- Do not invent a recommendation that is not in the ADR.
- If the ADR lacks a clear `Decision brief`, update the ADR first before asking for review.
- Include at most one recommended option in the next action.
- Mention only the key reason, not the full comparison table.
- Keep the response Korean-first.
- Keep status tokens such as `Proposed` / `Accepted` in English if useful.
- Also reflect the same decision brief summary in `workflow/STATUS.md` under `다음 추천 액션`.

Good response:

```markdown
수정한 파일:
- arch/adr-004-privacy-and-local-data-boundaries.md
- workflow/STATUS.md

현재 상태:
- ADR-004: Status: Proposed
- 구현은 ADR-004 승인 전까지 blocked입니다.

다음 액션:
- ADR-004 검토 필요.
  - 추천안: raw KakaoTalk 원문은 local private storage에만 보관하고, repo/doc에는 redacted sample만 남김
  - 이유: 금융 알림에는 개인 금융 정보가 포함될 수 있으므로 repo에 원문을 남기면 privacy risk가 커짐
  - 선택: 승인 / 수정 / 반려
```

Bad response:

```markdown
다음 액션:
- ADR-004를 검토하고 승인/수정/반려 의견을 주세요.
```

The bad response forces the owner to open the file even for a small decision and weakens the dashboard workflow.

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
8. Create initial empty directories and templates for `workflow/`, `spec/`, `arch/`, `doc/`, `tasks/`, and `reports/`.
9. Create or update `workflow/STATUS.md` as the single current dashboard.
10. Create or update `workflow/artifact-registry.md` as the compact artifact index.
11. Update `reports/progress.md` with the bootstrap result.
12. Ensure all user-facing summaries and review requests are Korean-first.
13. Stop before implementation.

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
- current `workflow/STATUS.md` summary
- approval needed before implementation

Do not include a long explanation unless the user asks.
Do not include repetitive compliance boilerplate such as `중요하게 지킨 것`.
Mention non-actions only when a stop gate or safety ambiguity matters.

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
- workflow/STATUS.md
- workflow/artifact-registry.md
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
- .agents/workflows/status-update.md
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
11. Low-noise user-facing response rule
12. Multi-agent usage rule
13. Optional sprint quality loop rule
14. ADR readability rule

Spec writing skill:
- Trigger when the user asks for a new feature, project scope, requirement, MVP, behavior, UX flow, data model, or implementation plan.
- Create concise files under spec/spec-{nnn}-{kebab-title}.md.
- Avoid one giant broad spec. Prefer specific specs.
- Include purpose, scope, non-goals, user flow, data, edge cases, acceptance criteria, and open questions.
- Stop for review before implementation when the spec changes architecture, storage, permissions, user data, or external integration.

ADR writing skill:
- Trigger when a meaningful technical decision is required.
- Create concise files under arch/adr-{nnn}-{kebab-title}.md.
- Start with a decision brief: recommended option, reason, owner action.
- Include 2-3 real alternatives; maximum 3 alternatives.
- If a hybrid/phased/tactic option is best, include it as one alternative rather than adding many variants.
- Use comparison tables by default.
- Use Mermaid diagrams when they clarify data flow, lifecycle, rollback, risk, or ownership.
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
8. Update `workflow/STATUS.md` and `reports/progress.md`.
9. Stop with a concise Korean summary:
   - files changed
   - current status / blocker
   - tests run, if any
   - risks remaining
   - next suggested milestone
   - whether human approval is needed
   Do not repeat generic compliance boilerplate. Mention non-actions only when safety or stop gates require it.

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
- Current dashboard goes into `workflow/STATUS.md`.
- Progress updates go into `reports/progress.md`.

## Low-noise response rule

Follow rules silently. Do not repeatedly report generic compliance checklists such as `중요하게 지킨 것`.

Default final response should include only:

- created/updated files
- current status / blocked state
- key recommendation or pending decision
- validation actually run, if any
- next recommended action

Mention non-actions only when safety, stop gates, or ambiguity require it.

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
- Decision brief at the top
  - recommended option
  - short reason
  - owner action required
- Context
- Decision to make
- Alternatives, 2-3 only; maximum 3
- Comparison table
- Mermaid diagram when it improves understanding
- Recommendation
- Decision
- Consequences
- Validation plan
- Rollback plan

For `Status: Proposed`, the `Decision` section must say `Pending owner review`.
For `Status: Accepted`, the `Decision` section must contain the selected option, rationale, and approval context.

ADR readability rules:

- Put the recommended solution and short reason at the top.
- Use a comparison table by default.
- Use Mermaid diagrams when they make the decision easier to understand.
- Keep alternatives to 2-3, maximum 3.
- Group minor variants as tactics under an alternative.
- Do not write a long text-only essay unless the owner explicitly asks for deep explanation.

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
7. Update `workflow/STATUS.md` and `reports/progress.md`.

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
- Update `workflow/STATUS.md` and `reports/progress.md` after changes.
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
Update `workflow/STATUS.md` and `reports/progress.md` after work.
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
- updated `workflow/STATUS.md` and `reports/progress.md`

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
It will compare up to 3 viable alternatives against the project constraints, show the recommended option at the top, and include a comparison table.
After you review it and approve or revise the recommendation, I will update the ADR to `Status: Accepted` and only then implement storage.
```

For storage, permission, sync, parser, schema, privacy, or data-loss-sensitive choices, the AI must prepare the ADR draft before asking for approval.

If there are more than 3 possible technologies, the AI must first group or eliminate weak candidates. For example, `DataStore` may be covered as a tactic for preferences/config rather than as a primary raw-message store alternative when it is not a realistic durable event-log store.

---

## 8. ADR readability and quality attributes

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

ADR format rule:

- Start with the recommended option and why.
- Keep the detailed explanation after the recommendation.
- Use tables for comparison.
- Use Mermaid when a flow or lifecycle is easier than prose.
- Keep alternatives to 2-3, maximum 3.

ADR comparison table example:

```markdown
## Decision brief

Recommended: B. SQLite direct for MVP raw message storage.

Why: it gives durable local storage and queryability without forcing full ORM/migration complexity before the raw message shape stabilizes.

Owner action: review and approve/revise/reject before implementation.

## Alternatives

| Option | Pros | Cons | Fit |
|---|---|---|---|
| A. JSONL | Simple append-only raw log | Weak query/dedup/recovery path | Good only for quick prototype |
| B. SQLite direct | Durable, queryable, no ORM overhead | More code than JSONL | Best MVP balance |
| C. Room on SQLite | Type-safe DAO and migration path | More setup before schema stabilizes | Best after model stabilizes |
```

Optional Mermaid example:

```mermaid
flowchart LR
    A[Notification] --> B[Raw Message Store]
    B --> C[Parser later]
    B --> D[Manual Review]
    C --> E[Normalized Finance Record]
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
8. Update `workflow/STATUS.md` and `reports/progress.md`.
Respond to the human owner in Korean.

Stop after documentation and planning.
Summarize:
- created/updated files
- proposed ADRs requiring review
- key decisions pending
- recommended first implementation milestone
- current `workflow/STATUS.md` summary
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
- Update `workflow/STATUS.md` and `reports/progress.md`.
- Respond to the human owner in Korean.

Final response:
- What changed
- Files changed
- Current status / blocker
- Tests/checks run
- Risks remaining
- Next recommended milestone

Do not include repetitive compliance boilerplate. Mention what was not done only when safety or stop gates require it.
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
- Update `workflow/STATUS.md` and `reports/progress.md`.
- Respond to the human owner in Korean.

Final response:
- Sprint accepted / needs revision / blocked
- Evidence checked
- Blocker / Major issues
- Minor / Cosmetic issues deferred
- Files changed
- Tests/checks run
- Next recommended milestone

Do not include repetitive compliance boilerplate.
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

Compare 2-3 viable alternatives. Maximum 3 alternatives.
If there are many variants, group minor variants as tactics under one alternative.

ADR style:
- put the recommended solution and short reason at the top
- use a comparison table
- use Mermaid when it clarifies flow, lifecycle, rollback, or risk
- keep the document concise and scannable

Include:
- decision brief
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
Do not include repetitive compliance boilerplate.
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
- Are there 2-3 real alternatives, with no more than 3?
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
  workflow/
    STATUS.md
    artifact-registry.md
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

## 17. Status-first workflow

### 17.1 Provider-neutral status command

Every provider should be able to run this workflow even if it does not support Cursor-style slash commands.

```text
Prompt: Show Project Status

Read `workflow/STATUS.md` first.
Then read only the active spec / ADR / task listed in STATUS if needed.
Do not implement anything.
Respond in Korean.

Show:
- current stage
- completed stages
- active artifacts
- pending owner decisions
- blockers
- validation state
- next recommended action
```

### 17.2 Status update workflow

Create `.agents/workflows/status-update.md` with this rule:

```markdown
# Status Update Workflow

1. Read `workflow/STATUS.md`.
2. Read only the artifact that changed.
3. Update the dashboard in Korean-first format.
4. Use Korean headings and Korean field labels in `workflow/STATUS.md`.
5. Keep artifact paths and lifecycle status keywords such as `Proposed` / `Accepted` in English when useful.
6. Update current mode, current stage, active artifacts, pending decisions, blockers, validation state, and next recommended action.
7. If an ADR is `Proposed`, mark implementation as blocked until it becomes `Accepted`.
8. If owner approval is needed, say so explicitly.
9. Do not change product code.
10. Respond in Korean with a concise status summary.
```

### 17.3 Status before stop rule

Before every stop, the agent must ensure that `workflow/STATUS.md` answers:

- What just happened?
- What is currently blocked?
- What should the owner review?
- What is the exact next action?
- Is implementation allowed or blocked?

If the answer is unclear, update STATUS before responding.

### 17.4 Cursor compatibility

Cursor may use `.cursor/commands/workflow-status.md` as a convenient command wrapper.  
Other providers may not have slash commands, so they must use the same file convention and plain prompt.

Cursor wrapper example:

```markdown
# Workflow Status

@workflow/STATUS.md

Read the status dashboard and summarize:
- current stage
- active artifacts
- pending decisions
- blockers
- next recommended action

Do not implement code.
Respond in Korean.
```

The source of truth remains `workflow/STATUS.md`, not the Cursor command.

---

## 18. Practical defaults for personal projects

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

## 19. What not to do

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

## 20. Definition of done for harness initialization

The init task is done when:

- `AGENTS.md` exists and is concise.
- Provider adapters exist if relevant.
- Skills exist for spec, ADR, and concept docs.
- Workflows exist for project init, ADR review, and implementation cycle.
- `docs/project/charter.md` is a fillable template.
- `workflow/STATUS.md` exists and shows current stage / next action.
- `workflow/artifact-registry.md` exists or has an initial template.
- `reports/progress.md` exists.
- No product code has been implemented yet.
- The agent stops in Korean with a concise summary of `workflow/STATUS.md` and asks for the next owner decision or milestone.

---

## 21. Recommended first manual review checklist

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


---

## Appendix C. v1.9 retrofit prompt

Use this prompt when an existing project already uses v1.7/v1.8 but the next action does not summarize the ADR recommendation.

```text
Prompt: Apply Harness v1.9 Next Action Decision Brief Fix

현재 프로젝트에 Project Init Harness Standard v1.9 보정을 적용해줘.

목표:
- 다음 액션이 ADR 검토/승인 요청이면, 해당 ADR의 Decision brief를 읽고 추천안과 이유를 다음 액션에 함께 요약한다.
- 단순한 결정은 사용자가 문서를 열지 않고도 승인/수정/반려 판단을 할 수 있게 한다.
- 복잡하거나 위험한 결정은 “문서 확인 권장”을 명시한다.

해야 할 일:
1. AGENTS.md에 v1.9 Next-action decision brief rule을 추가한다.
2. workflow/STATUS.md의 다음 추천 액션에 ADR 추천안/이유/선택지를 포함하도록 갱신한다.
3. workflow/artifact-registry.md에 필요한 상태 변경이 있으면 반영한다.
4. reports/progress.md에 이번 harness 보정 작업을 기록한다.

규칙:
- 추천안은 ADR 상단 Decision brief 기준으로 요약한다.
- ADR에 Decision brief가 없거나 모호하면 ADR을 먼저 보정한다.
- 제품 코드는 수정하지 않는다.
- ADR을 owner 승인 없이 Accepted로 바꾸지 않는다.
- remote push 하지 않는다.
- 결과는 한국어로 간결하게 요약한다.

응답 형식:
- 수정한 파일
- 현재 상태
- 다음 액션
```
