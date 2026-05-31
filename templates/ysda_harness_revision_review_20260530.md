# YSDA Harness Revision Review — 2026-05-30

## 1. Bottom line

This revision should be treated as a consolidation of existing hard-earned project practice, not a replacement by a new external methodology.

The user's earlier project artifacts — project map, history, AI history, prompt trace, token-saving devtools, provider-specific instructions — were already moving toward what the current harness language calls runtime context, skills, agent I/O, ADR, and traceability. The right move is therefore not to discard those lessons, but to normalize their names, reduce duplication, and keep only the parts that improve resumability and decision quality.

## 2. Why this revision is justified

The revision exists because the project portfolio has accumulated different generations of workflow:

- Early projects used project_map / history / AIHistory style artifacts.
- Later projects added AGENTS.md, STATUS, ADR, quality bar, manual test, and prompt files.
- Different projects started at different times, so VILA, InkNote, FORA, MYOT, Publisher, and newer apps are not aligned.
- AI provider switching introduced repeated context switching cost.
- Token-saving helper scripts and DevTools became similar to provider-native skills and agent workflows.
- Education/harness exposure confirmed that the user's own direction was not isolated; broader AI-assisted development practices are converging toward similar artifact-based workflows.

The correct response is to standardize vocabulary and artifact boundaries while keeping the useful local knowledge.

## 3. What improves

### 3.1 Better continuity across projects

A common structure makes it easier to resume old projects, hand work to a different AI provider, or compare project status across the portfolio.

### 3.2 Better decision traceability

ADR candidates and baseline ADRs prevent hidden choices from disappearing. This matters especially for storage, sync, rollback, external input, and privacy boundaries.

### 3.3 Less context switching

The Runtime Context Rule keeps daily work focused on AGENTS.md, STATUS, and the active artifact instead of reloading large standards every time.

### 3.4 Better preservation of previous learning

project_map does not disappear. Its useful role moves into current-architecture.md. history moves into progress.md. AIHistory/prompt traces become reports/progress, qna-log, task files, or release notes depending on usefulness.

### 3.5 Better sharing

Using more standard terms — ADR, quality bar, traceability, roles, IO contract, skill, workflow — makes projects easier to explain to others than a purely personal vocabulary.

## 4. What could get worse

### 4.1 Small work can become slow

The biggest risk is that the harness turns every small task into spec → ADR → final architecture → test plan → task → eval. This is why v2.7 adds the Fast MVP exception.

### 4.2 Token and latency cost can increase

If agents read the full standard every time, token cost grows and answers become slower. This is why the standard must remain bootstrap/reference only.

### 4.3 Q&A logs can become garbage

If every chat is stored, qna-log becomes unusable. v2.7 restricts capture to reusable project-relevant knowledge and normally limits qna-log additions to 5 entries per session.

### 4.4 DevTool unification can become a new project

A unified ysdadev-style orchestrator may be attractive, but it risks becoming another long-running product to maintain. v2.7 therefore keeps DevTool standardization at the contract level only: command vocabulary, safety semantics, compact output, and validation expectations.

### 4.5 Existing project adoption can become guilt-driven audit

Existing projects will always contain legacy debt. Adoption should create visibility, not pause development. The checkpoint mechanism is the safety valve.

## 5. Recommendation on old artifacts

### Keep, but remap

| Old artifact / habit | New home | Keep? |
|---|---|---|
| project_map | arch/current-architecture.md | Yes, as structure + flow snapshot |
| history.md | reports/progress.md | Yes, as milestone/change history |
| AIHistory | reports/progress.md / qna-log.md / task files / archive | Selectively |
| provider-specific instructions | thin adapters pointing to AGENTS.md | Yes, but no duplication |
| token-saving DevTools | project-local skills/adapters | Yes, but contract-level standardization only |
| prompt files | tasks/ or workflow/NEXT.md or reports/progress.md | Yes, when reusable |
| ad-hoc reasoning notes | ADR candidate / qna-log / open-questions | Only when useful |

### Do not keep as-is

- Long duplicated rules in every provider file.
- Full AI chat transcripts inside repo.
- Per-project unique command vocabulary when a common one is sufficient.
- Huge README before architecture/current-state is understood.
- Micro-checkpoints that create approval fatigue.

## 6. DevTool stance

Do not build a unified cross-project orchestrator now.

The practical stance is:

```text
Harness = document / decision / state / quality / trace standard
DevTool = project-local skill / adapter
AI provider = execution surface: agent, skill, MCP, project instruction
Portfolio orchestrator = deferred until repeated friction proves it is worth maintaining
```

This avoids turning the harness itself into another unfinished platform project.

## 7. Version changes made

### Init Harness v2.7

- Added Fast MVP exception.
- Changed task rule to keep user-visible milestones large.
- Tightened concept capture and qna-log noise control.
- Changed DevTool contract to explicitly avoid unified cross-project orchestrator by default.
- Kept provider-neutral, project-neutral framing.

### Existing Project Adoption v2.1

- Synced references to Init v2.7.
- Fixed baseline ADR filename to `arch/adr-000-existing-architecture-baseline.md` consistently.
- Added Fast MVP alignment for existing personal projects.
- Tightened knowledge capture/qna-log rules.
- Added explicit “do not create unified DevTool/orchestrator during adoption” guidance.

## 8. Final judgment

This revision is worth adopting.

It does not throw away the user's previous method. It converts it into a more standard, shareable, lower-friction operating model. The important guardrail is to keep the harness as a lightweight runtime system, not an enterprise process or a new platform project.
