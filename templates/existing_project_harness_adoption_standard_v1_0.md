# Existing Project Harness Adoption Standard v1.0

> Purpose: Apply YSDA Harness to an existing project without turning maintenance into a multi-day documentation project.
>
> Core idea: First understand and stabilize the current project. Then record important decisions and hidden risks as reviewable artifacts. Do not block ordinary development on every legacy issue.

---

## 1. What this standard is for

This standard is for existing projects that already have code, history, structure, and possibly undocumented decisions.

Use it when you want to:

- introduce `AGENTS.md`, `workflow/STATUS.md`, ADR, QA, and maintenance rules into an existing repo
- understand the current architecture before changing it
- discover hidden structural problems or missing decisions
- identify candidate ADRs without forcing every legacy issue into a blocking gate
- preserve momentum while making future AI-assisted work safer and more traceable

Do not use this as a full rewrite plan. The first goal is **visibility**, not refactoring.

---

## 2. Main principle

Existing project adoption must follow this order:

```text
Understand current state
→ install lightweight harness
→ identify risky decisions and legacy debt
→ mark blocking vs non-blocking
→ continue development with better guardrails
```

The agent must not do this:

```text
Scan repo
→ discover many issues
→ create many ADRs
→ block implementation until everything is solved
```

That turns harness into a burden.

---

## 3. Adoption modes

Choose the smallest mode that gives enough control.

| Mode | Use when | Required artifacts | Blocking level |
|---|---|---|---|
| Lite | small utility, mostly working app, personal tool | `AGENTS.md`, `workflow/STATUS.md`, `doc/current-state.md`, `.gitignore` review | minimal |
| Standard | actively maintained personal project | Lite + `arch/adr-000-existing-architecture-baseline.md`, `arch/current-architecture.md`, `quality/quality-bar.md`, `qa/manual-test-checklist.md` | only current-risk blockers |
| Audit | project is messy or risky but you are not ready to refactor | Standard + `arch/legacy-architecture-review.md`, `workflow/adr-candidates.md`, `quality/technical-debt-register.md` | no blocking by default |
| Full | certification, course assignment, company design review, public template | traceability, final architecture, eval reports, release checklist | explicit owner approval |

Default for YSDA personal projects: **Standard**.

Use **Audit** only when the project has unknown structural risks.

---

## 4. Mandatory runtime context rule

The full init harness or this adoption standard is a bootstrap/reference document.

During normal work, the agent should read only:

```text
AGENTS.md
workflow/STATUS.md
active task/spec/ADR/QA file
relevant source files
```

The agent may read the full standard only when:

- adopting harness into an existing project
- upgrading the harness
- performing explicit architecture audit
- the owner explicitly asks for it

---

## 5. Required output structure for existing project adoption

For Standard mode, create or update only these files first:

```text
AGENTS.md
workflow/STATUS.md
workflow/artifact-registry.md
doc/current-state.md
arch/adr-000-existing-architecture-baseline.md
arch/current-architecture.md
quality/quality-bar.md
qa/manual-test-checklist.md
reports/progress.md
```

For Audit mode, additionally create:

```text
arch/legacy-architecture-review.md
workflow/adr-candidates.md
quality/technical-debt-register.md
maintenance/repo-hygiene-report.md
```

Do not create `spec/`, `qa/test-cases-*`, `traceability-matrix`, or `final-architecture.md` unless the current project needs them for the next milestone.

---

## 6. Folder namespace rule

Use these canonical folders:

| Folder | Purpose |
|---|---|
| `workflow/` | owner dashboard, artifact registry, roles, I/O contract, status |
| `arch/` | ADRs, architecture baseline, current architecture, architecture review |
| `spec/` | future feature specs only |
| `doc/` | project context, glossary, concept notes, observations |
| `quality/` | quality bar, technical debt register |
| `qa/` | manual checklist, test plans, test cases, sample inputs |
| `reports/` | progress and evaluation reports |
| `maintenance/` | repo hygiene, gitignore review, cleanup reports |
| `release/` | release checklist, release notes |

Do not create both `doc/` and `docs/` unless the repo has a real hosted documentation site.

Default: use `doc/`.

---

## 7. Existing project baseline ADR

Always create `arch/adr-000-existing-architecture-baseline.md`.

This is not a new decision. It records what already exists.

Template:

```markdown
# ADR-000 Existing Architecture Baseline

Status: Accepted
Date: YYYY-MM-DD

## Decision brief

Recommended: Treat the current project architecture as the baseline until a future ADR changes it.

Why: This project already has working code. The harness adoption should not rewrite history or force immediate refactoring.

Owner action: Use this ADR as the starting point for future changes.

## Current baseline

- Main language/platform:
- Build system:
- UI framework:
- Storage:
- External dependencies:
- Deployment/runtime:

## Known uncertainty

- Original rationale may be undocumented.
- Some decisions may have been accidental or tool-generated.
- Future changes should create new ADRs only when they affect architecture, data safety, deployment, privacy, or rollback.

## Consequences

- The existing structure is not automatically treated as ideal.
- It is treated as the current truth.
- Future improvements should be incremental and documented.
```

---

## 8. Legacy issue classification

When the agent discovers problems, classify them. Do not turn everything into ADR.

| Type | Meaning | Blocking? | Where to record |
|---|---|---|---|
| Active blocker | breaks build/test/data safety now | yes | `workflow/STATUS.md` |
| Missing decision | architectural decision not documented | maybe | `workflow/adr-candidates.md` |
| Structural debt | architecture is awkward but working | no by default | `arch/legacy-architecture-review.md` |
| Technical debt | code/build/test quality issue | no by default | `quality/technical-debt-register.md` |
| Repo hygiene issue | `.gitignore`, binaries, secrets, cache | commit gate only | `maintenance/repo-hygiene-report.md` |
| UX debt | usability issue | no by default | `workflow/STATUS.md` or task backlog |

Only these should block implementation:

- data loss risk
- privacy/security leak
- build cannot run
- test cannot run for active milestone
- irreversible migration/storage/schema change without ADR
- remote push/public release with unreviewed sensitive files

Legacy design debt should become a checkpoint, not a gate.

---

## 9. ADR candidate rule

The agent may suggest ADR candidates, but must not flood the project.

Rules:

- Maximum 5 ADR candidates in one adoption run
- Maximum 3 alternatives per candidate
- Each candidate must include why it matters
- Each candidate must have priority: High / Medium / Low
- Each candidate must mark blocking: Yes / No
- Default blocking is No

Use this file:

```text
workflow/adr-candidates.md
```

Template:

```markdown
# ADR Candidates

## Summary

| ID | Candidate decision | Priority | Blocking | Why it matters |
|---|---|---:|---:|---|
| ADR-CAND-001 | Example | Medium | No | Example reason |

## ADR-CAND-001 — <title>

Decision brief:
- Recommended next step:
- Why:
- Blocking: No

Alternatives:
| Option | Description | Pros | Cons |
|---|---|---|---|
| A | Current approach | no immediate change | may keep debt |
| B | Incremental improvement | safer | needs work |
| C | Larger redesign | cleaner | higher risk |

Suggested timing:
- Now / Next milestone / Later
```

---

## 10. Technical debt register rule

Technical debt is useful only if it does not become a guilt list.

Create:

```text
quality/technical-debt-register.md
```

Use concise records:

```markdown
# Technical Debt Register

| ID | Area | Issue | Risk | Suggested checkpoint | Blocking |
|---|---|---|---|---|---|
| DEBT-001 | Build | Example | Medium | before next release | No |
```

Rules:

- Do not create more than 10 debt items in one adoption run.
- Do not block development on old debt unless it affects the active milestone.
- If a debt item needs a decision, link it to `workflow/adr-candidates.md`.

---

## 11. Current architecture document

Create:

```text
arch/current-architecture.md
```

This is a snapshot, not a redesign.

It should include:

- one-line architecture summary
- runtime flow
- key modules/directories
- data flow
- build/test/run commands
- external dependencies
- known assumptions
- known risks

Prefer Mermaid when useful:

```mermaid
flowchart LR
    Input[External Input] --> App[Application]
    App --> Storage[Storage]
    App --> UI[User Interface]
    App --> Export[Export or Output]
```

Do not over-describe implementation details.

---

## 12. Quality bar for existing projects

Create or update:

```text
quality/quality-bar.md
```

Keep it short. For most personal projects, 5 to 7 items are enough.

Recommended categories:

| Quality | Question |
|---|---|
| Data Safety | Can user data be lost or corrupted? |
| Privacy | Can private files, logs, messages, or secrets leak into repo/cloud? |
| Testability | Can the main workflow be checked without heroic manual work? |
| Recoverability | Can the project recover from partial failure or bad input? |
| Maintainability | Can future AI sessions understand the project quickly? |
| Observability | Can failures be diagnosed from logs/status/reports? |
| Simplicity | Is the project avoiding unnecessary architecture? |

---

## 13. Repo hygiene adoption

Run repo hygiene before the first commit after adoption.

Check:

- `.gitignore`
- build outputs
- cache folders
- local tools
- screenshots
- private data
- secrets
- generated binaries
- uploaded examples
- old temporary files

Create if needed:

```text
maintenance/repo-hygiene-report.md
```

Do not remove files blindly. Report suspicious files first unless clearly safe.

Use the separate Gitignore / Repo Hygiene Maintenance Harness when available.

---

## 14. README adoption rule

Do not write a large README before understanding the project.

README timing for existing project adoption:

```text
current-state documented
→ baseline ADR created
→ current architecture snapshot created
→ quality bar created
→ README update
```

README should be a map, not a duplicated design document.

README should include:

- project one-line purpose
- current status link: `workflow/STATUS.md`
- quick start
- build/test/run commands
- documentation map
- repository structure
- privacy/data safety note if relevant
- maintenance workflow

Example documentation map:

```markdown
## Documentation Map

- [Current Status](workflow/STATUS.md)
- [Artifact Registry](workflow/artifact-registry.md)
- [Current Architecture](arch/current-architecture.md)
- [Architecture Baseline ADR](arch/adr-000-existing-architecture-baseline.md)
- [Quality Bar](quality/quality-bar.md)
- [Manual Test Checklist](qa/manual-test-checklist.md)
- [Technical Debt Register](quality/technical-debt-register.md)
- [ADR Candidates](workflow/adr-candidates.md)
```

---

## 15. User-facing response rule

Responses to the owner should be Korean-first.

Keep technical tokens in English when useful:

- `AGENTS.md`
- `Status: Accepted`
- `ADR`
- `build`
- `test`
- `commit`
- file paths
- commands

Do not repeatedly output compliance checklists like:

```text
중요하게 지킨 것:
- 구현하지 않았습니다.
- push하지 않았습니다.
- ...
```

Instead use:

```text
수정한 파일:
현재 상태:
다음 액션:
```

If the next action is an ADR review, include Decision brief summary:

```text
다음 액션:
- ADR-00X 검토 필요
  - 추천안:
  - 이유:
  - 선택: 승인 / 수정 / 보류
```

---

## 16. Minimal execution prompt

Use this for existing project adoption.

```text
Prompt: Adopt Existing Project into YSDA Harness

Local: <existing-project-path>
Git: <remote-or-none>
Purpose: <current project purpose>
Harness: <path-to-existing-project-harness-adoption-standard.md>
Init Harness: <path-to-project-init-harness-standard-v2_4.md, optional>

기존 프로젝트에 YSDA Harness를 적용해줘.
제품 코드는 수정하지 말고, 현재 구조를 먼저 이해하고 harness-lite/standard 산출물만 보강해줘.

목표:
- 현재 구조와 실행 방법을 문서화
- AGENTS.md와 STATUS.md 추가/정리
- 기존 architecture baseline ADR 작성
- 생각하지 못했던 구조적 문제와 ADR 후보를 도출
- 단, legacy/technical debt는 blocking gate로 만들지 말고 checkpoint로 기록
- 구현은 하지 말고 현재 상태/다음 액션을 한국어로 요약
```

---

## 17. Standard adoption prompt

Use this when the project is actively maintained.

```text
Prompt: Apply YSDA Harness Standard Adoption

현재 프로젝트에 Existing Project Harness Adoption Standard를 적용해줘.

먼저 읽을 것:
- README.md if present
- package/build config files
- source tree overview
- existing docs
- git status

해야 할 일:
1. 제품 코드는 수정하지 않는다.
2. 현재 프로젝트 구조와 실행 방법을 파악한다.
3. 다음 파일을 생성/업데이트한다.
   - AGENTS.md
   - workflow/STATUS.md
   - workflow/artifact-registry.md
   - doc/current-state.md
   - arch/adr-000-existing-architecture-baseline.md
   - arch/current-architecture.md
   - quality/quality-bar.md
   - qa/manual-test-checklist.md
   - reports/progress.md
4. 필요하면 다음 audit 파일을 생성한다.
   - workflow/adr-candidates.md
   - arch/legacy-architecture-review.md
   - quality/technical-debt-register.md
   - maintenance/repo-hygiene-report.md
5. ADR 후보는 최대 5개만 제시한다.
6. Alternatives는 후보당 최대 3개만 사용한다.
7. legacy/technical debt는 active blocker가 아니면 blocking gate로 만들지 않는다.
8. workflow/STATUS.md는 한국어 owner dashboard로 작성한다.
9. 다음 액션에는 현재 개발을 막는 blocker와 나중에 볼 checkpoint를 분리한다.

하지 말 것:
- 제품 코드 수정 금지
- dependency 추가 금지
- schema/migration 변경 금지
- remote push 금지
- 모든 문제를 ADR로 만들지 말 것
- legacy debt를 이유로 구현을 무기한 block하지 말 것

응답 형식:
- 수정한 파일
- 현재 상태
- 발견한 구조적 문제 요약
- ADR 후보 요약
- 다음 액션

응답은 한국어로 간결하게 작성해줘.
```

---

## 18. Decision rule after adoption

After adoption, the project should proceed like this:

```text
If current milestone can continue safely:
    continue implementation with AGENTS.md + STATUS.md
Else if there is active blocker:
    resolve blocker first
Else if legacy debt exists:
    record as checkpoint and continue
```

Do not pause the project just because the audit found old problems.

Harness should create clarity, not paralysis.

---

## 19. Suggested location in YSDA Harness repo

Store this file as:

```text
templates/existing_project_harness_adoption_standard_v1_0.md
```

Suggested related files:

```text
templates/project_init_harness_standard_v2_4.md
templates/maintenance_gitignore_harness_standard_v1_0.md
docs/project-start-method.md
docs/existing-project-adoption-method.md
prompts/existing-project-adoption.md
```

---

## 20. Owner checkpoint

Before running this on an existing project, answer only these:

```text
Project:
Purpose:
Mode: Lite / Standard / Audit / Full
Can code be modified? No by default
Can dependencies be changed? No by default
Can remote push happen? No
```

Default answer:

```text
Mode: Standard
Code modification: No
Dependency change: No
Remote push: No
Legacy debt blocking: No unless active risk
```
