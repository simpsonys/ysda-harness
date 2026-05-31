# Project Init Harness Standard v2.3

> Bootstrap/reference document. Do not load this full document during normal project work.
> Project-neutral standard. Project-specific examples must be generated in the target repository, not hardcoded in this standard.

## 0. Purpose

This harness exists to make AI-assisted projects understandable, reviewable, and resumable.

Core principle:

> Do not just build with AI. Build a system where AI work leaves understandable traces.

The owner must not be forced to choose architecture or implementation options without a readable artifact first.

## 0.1 Project-neutrality rule

This standard must not hardcode a specific project, product, repository, platform, framework, or domain.

Allowed:

- generic placeholders such as `<project-name>`, `<core-feature>`, `<platform>`, `<input-channel>`
- conditional examples such as “for Android apps”, “for web services”, “for data pipelines”
- reusable categories such as external input, private data, local storage, sync, export, release

Not allowed in the standard:

- concrete project names
- concrete repository paths
- domain-specific feature names that belong to only one project
- generated ADR/spec/task names from a specific project

Project-specific details belong in the target project's generated artifacts, not in this bootstrap standard.

## 1. Bootstrap vs Runtime Rule

### 1.1 Bootstrap/reference document

`project_init_harness_standard_v2_3.md` is used only for:

- initializing a new project
- retrofitting this harness into an existing project
- upgrading the harness itself
- when the owner explicitly asks to apply a newer harness version

### 1.2 Runtime context rule

During normal project work, the agent must read only:

1. `AGENTS.md`
2. `workflow/STATUS.md`
3. the active spec / ADR / task directly relevant to the current work
4. task-specific skill or workflow files only when needed

Do not read the full Project Init Harness Standard during normal work.

## 2. User-facing language rule

The owner-facing output must be Korean-first.

Use English for:

- filenames
- commands
- APIs
- identifiers
- status lifecycle tokens such as `Proposed`, `Accepted`, `Rejected`, `Blocked`
- code-facing terms where English is clearer

`workflow/STATUS.md` is an owner dashboard and must be Korean-first.

## 3. Required runtime artifacts

### 3.1 Minimum bootstrap artifacts

A newly initialized project should create or update:

```text
AGENTS.md
workflow/STATUS.md
workflow/artifact-registry.md
workflow/ROLES.md
workflow/IO-CONTRACT.md
workflow/traceability-matrix.md
quality/quality-bar.md
reports/progress.md
```

Provider-specific adapters are optional:

```text
CLAUDE.md
GEMINI.md
.cursor/rules/*
.agents/skills/*
.agents/workflows/*
```

The source of truth is:

```text
AGENTS.md
workflow/STATUS.md
workflow/ROLES.md
workflow/IO-CONTRACT.md
```

## 4. Minimal execution prompt

Use this when starting a new project:

```text
Prompt: Init Project Harness

Local: <local-project-path>
Git: <git-remote-or-none>
Purpose: <project purpose>

첨부 Init Harness 기준으로 초기화만 해줘.
제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

If the agent cannot access attachments reliably:

```text
Harness path: <path-to-project_init_harness_standard_v2_3.md>
```

## 5. Workflow dashboard rule

`workflow/STATUS.md` is the single-page dashboard for the owner.

It must show:

- 현재 단계
- 현재 milestone
- 구현 가능 여부
- 대기 중인 결정
- Blocker
- 읽어야 할 핵심 문서
- 다음 액션
- 다음 액션의 Decision brief 요약

### 5.1 STATUS next action format

When the next action is ADR/spec review, include the brief directly:

```markdown
## 다음 액션

- `ADR-004` 검토 필요.
  - 추천안: <Decision brief의 Recommended 요약>
  - 이유: <Decision brief의 Why 요약, 1~2줄>
  - 선택: 승인 / 수정 / 반려
```

Do not merely say “review ADR-004.”

Simple decisions should often be decidable from `STATUS.md` without opening the full ADR.
For risky decisions, state “문서 확인 권장”.

## 6. Phase checklist rule

The harness should expose phase progress, but personal projects must not be forced into an 8-phase enterprise process.

Use this lightweight phase checklist by default:

```markdown
## Phase checklist

- [ ] **Phase 0** — Project harness 초기화 → `AGENTS.md`, `workflow/STATUS.md`
- [ ] **Phase 1** — 문제/목표 정의 → `spec/*`, `workflow/architecture-drivers.md` 또는 `quality/quality-bar.md`
- [ ] **Phase 2** — 핵심 결정 정리 → `arch/adr-*` (`Proposed` → `Accepted`)
- [ ] **Phase 3** — 최종 구조 정리 → `arch/final-architecture.md`
- [ ] **Phase 4** — 구현 준비성 확인 → `tasks/*`, `qa/test-plan-*`, `qa/test-cases-*`
- [ ] **Phase 5** — 구현 sprint → code + tests + `reports/progress.md`
- [ ] **Phase 6** — 평가/수정 → `reports/eval/*`, `qa/manual-test-checklist.md`
- [ ] **Phase 7** — release/readiness → `release/release-checklist.md`
```

For training, certification, architecture evaluation, or high-risk systems, the agent may expand to a full 8-phase architecture workflow. Do not use the full phase model by default for small personal projects.

## 7. Agent / I/O rule

### 7.1 `workflow/ROLES.md`

Every project must define role mapping.

Minimum roles:

| Role | Responsibility | Default usage |
|---|---|---|
| Owner | 목적, 승인, trade-off 최종 판단 | Always |
| Planner | spec/task/phase 제안 | When planning |
| Architect | ADR, final architecture, quality trade-off | For architecture decisions |
| Implementer | code implementation | For implementation |
| Evaluator / QA | test plan, TC, evaluation report | Before/after implementation |
| UX Reviewer | UX flow, wording, interaction friction | UI-facing work only |
| Documenter | docs/status/artifact registry cleanup | When documentation changes |

MultiAgent is optional, not default.
Use multiple roles only when separation actually improves quality:

- architecture trade-off
- privacy/security/storage risk
- UI/UX review
- evaluation after implementation
- repeated failure after 2 attempts

### 7.2 `workflow/IO-CONTRACT.md`

Every role must have explicit input/output expectations.

Example:

| Agent role | Inputs | Outputs | Must not do |
|---|---|---|---|
| Planner | STATUS, active spec, owner request | task proposal, next artifact list | implement code |
| Architect | spec, quality-bar, previous ADRs | `arch/adr-*`, `arch/final-architecture.md` | mark ADR Accepted without owner approval |
| Implementer | accepted ADRs, final architecture, task, test plan | code, tests, build result | change architecture silently |
| Evaluator | task, TC, built app, logs | `reports/eval/*`, bug list | rewrite product code unless asked |
| Documenter | changed files, decisions, eval result | STATUS, registry, progress | invent decisions |

This prevents “agent가 알아서 했는데 뭘 했는지 모름” 상태.

## 8. Spec rule

Specs must be short, concrete, and reviewable.

Use specific filenames:

```text
spec/spec-001-<specific-title>.md
```

Avoid broad files such as:

```text
spec/product-spec.md
spec/all-requirements.md
```

A spec should include:

- 목적
- 포함 범위
- 제외 범위
- user-visible behavior
- acceptance criteria
- related ADRs / tests

## 9. ADR rule

### 9.1 Two-step ADR protocol

Architecture decisions must follow:

```text
Status: Proposed
→ owner review
→ Status: Accepted / Rejected / Superseded
→ implementation
```

Do not ask the owner to choose from options without first writing a readable `Proposed` ADR.

### 9.2 ADR format

Each ADR should be concise and decision-oriented.

Required top section:

```markdown
## Decision brief

Recommended: <추천안>

Why: <짧은 이유>

Owner action: review / approve / revise / reject before implementation.
```

### 9.3 Alternative limit

- Minimum: 2 alternatives
- Normal: 3 alternatives
- Maximum: 3 alternatives

Do not list every theoretical option.
Hybrid/phased/tactic details should be included inside the most relevant option, not expanded into many extra alternatives.

### 9.4 Visual explanation rule

Use tables by default.
Use Mermaid when it makes the decision easier to understand.

ADR should not become a long essay.

## 10. Final architecture rule

ADRs are individual decisions. Before implementation, the accepted ADRs must be integrated into:

```text
arch/final-architecture.md
```

This document must show:

- final runtime structure
- key components
- data flow
- accepted ADR summary
- implementation boundaries
- explicit non-goals
- test/evaluation hooks
- Mermaid architecture or flow diagram when useful

Implementation should not begin if final architecture is missing for a non-trivial project.

## 11. Quality Bar Lite

Personal projects still need quality requirements, but not enterprise-heavy quality documents.

Create:

```text
quality/quality-bar.md
```

Limit to 5–7 quality bars.

Recommended categories:

| Category | Meaning |
|---|---|
| Data Safety | 데이터 손실/오염/원치 않는 유출 방지 |
| Privacy | 개인 정보/원문/민감 데이터 경계 |
| Testability | 실제 외부 도구 없이도 테스트 가능한가 |
| Observability | 실패 원인과 상태를 볼 수 있는가 |
| Recoverability | 삭제/오류/마이그레이션에서 회복 가능한가 |
| Simplicity | MVP가 불필요하게 복잡해지지 않는가 |
| Maintainability | 다음 agent/session이 이해하고 수정 가능한가 |

For projects that handle personal, financial, health, credential, customer, or private raw data, Data Safety / Privacy / Testability / Observability are mandatory.

## 12. Traceability Lite

Create:

```text
workflow/traceability-matrix.md
```

The purpose is not bureaucracy. It is to ensure every important feature has a decision and a test.

Minimum table:

| Need / Feature | Spec | ADR | Quality Bar | Test Case | Status |
|---|---|---|---|---|---|
| Core input capture | `spec-001` | `ADR-002`, `ADR-003` | Data Safety, Testability | `TC-001` | Planned |

Do not create a huge matrix. Keep it short and useful.

## 13. Test and evaluation gate

Before implementation, non-trivial work must have:

```text
qa/test-plan-001-<title>.md
qa/test-cases-001-<title>.md
```

For projects receiving external inputs, events, webhooks, files, messages, Intents, notifications, CLI arguments, or API requests, include:

- valid input
- missing required field
- malformed input
- duplicate input
- persistence check
- UI/state update check
- export / delete / archive behavior if applicable
- privacy boundary check

After implementation, create:

```text
reports/eval/eval-001-<title>.md
```

Evaluation should report:

- build/test result
- passed/failed TC
- manual smoke result
- known issues
- next fix recommendation

## 14. Manual test and debugging docs

Before MVP release, create:

```text
qa/manual-test-checklist.md
qa/sample-inputs.md        # or qa/fixtures/*
ops/debugging-guide.md
release/release-checklist.md
```

### 14.1 `qa/sample-inputs.md`

Must make it possible to test without external automation tools when practical.
For platform-specific input channels, include reproducible command examples where possible, such as CLI commands, curl requests, adb commands, fixture files, or local test scripts.

### 14.2 `ops/debugging-guide.md`

Include:

- how to reproduce
- log tags
- relevant platform commands, such as adb, curl, CLI commands, or local scripts
- data/export location
- common failure causes
- recovery steps

## 15. Implementation Readiness Gate

Before product code implementation, the agent must verify:

```text
AGENTS.md
workflow/STATUS.md
active spec
accepted ADRs
arch/final-architecture.md
quality/quality-bar.md
qa/test-plan-*.md
qa/test-cases-*.md
task file
```

If any required artifact is missing, do not implement code. Create the missing review artifact first and stop for owner review if a decision is required.

## 16. Proactive next-artifact rule

If the next action is to create a review artifact such as spec/ADR/doc/test plan/final architecture/quality bar/status update, do not merely recommend it. Create it.

But:

- keep ADRs `Status: Proposed`
- do not implement code before approval
- do not mark decisions `Accepted` without owner approval

## 17. Low-noise response rule

User-facing responses should be concise.

Default response format:

```markdown
수정한 파일:
- ...

현재 상태:
- ...

다음 액션:
- ...
```

Do not repeat compliance checklists such as:

- 구현하지 않았습니다
- push하지 않았습니다
- dependency 추가하지 않았습니다

Only mention non-actions when:

- the owner asked
- a stop gate blocked work
- safety or data loss risk requires explicit notice
- ambiguity could cause misunderstanding

## 18. Git and safety rules

- Do not push without explicit owner approval.
- Do not overwrite existing remotes silently.
- If remote mismatch is detected, stop and ask.
- Do not delete data or migration paths without ADR.
- Do not store private raw data in repo docs.
- Use redacted examples for docs and tests.

## 19. Existing project retrofit mode

For existing projects, do not force full retroactive documentation.

Create only:

```text
AGENTS.md
workflow/STATUS.md
workflow/ROLES.md
workflow/IO-CONTRACT.md
workflow/artifact-registry.md
quality/quality-bar.md
docs/current-state.md
arch/adr-000-existing-architecture-baseline.md
```

Then apply spec/ADR/test rules only to new work going forward.

## 20. Provider adapter guidance

### 20.1 Codex / OpenAI

Use `AGENTS.md` as the main runtime rule file.
For project init or architecture risk, use medium/high reasoning. For routine implementation, medium is usually enough.

### 20.2 Claude Code

Create `CLAUDE.md` as a thin adapter that points to `AGENTS.md` and `workflow/STATUS.md`.
Do not duplicate the full harness.

### 20.3 Cursor

Create `.cursor/rules/*` only as thin adapters.
Slash-command-like behavior should map to existing workflow files rather than duplicating logic.

### 20.4 Antigravity / Gemini

Use `.agents/skills/*` and `.agents/workflows/*` for role-specific workflows if supported.
Keep `AGENTS.md` and `workflow/STATUS.md` as source of truth.

## Appendix A. v2.3 Retrofit Prompt

```text
Prompt: Apply Harness v2.3 Agent I/O, Quality, Traceability, and Evaluation Gate

현재 프로젝트에 Project Init Harness Standard v2.3 보정 내용을 적용해줘.

목표:
- workflow/ROLES.md와 workflow/IO-CONTRACT.md를 추가해서 Agent 역할과 입출력 계약을 명확히 한다.
- quality/quality-bar.md를 추가해서 개인 프로젝트에 맞는 Quality Bar Lite를 정의한다.
- workflow/traceability-matrix.md를 추가해서 spec/ADR/quality/test 연결을 추적한다.
- 구현 시작 전 final architecture와 test/evaluation artifact가 준비되도록 한다.
- workflow/STATUS.md를 한국어 dashboard로 유지한다.

해야 할 일:
1. AGENTS.md에 Runtime Context Rule, Agent I/O Rule, Quality Bar Lite, Traceability Lite, Implementation Readiness Gate를 반영한다.
2. workflow/ROLES.md를 생성 또는 업데이트한다.
3. workflow/IO-CONTRACT.md를 생성 또는 업데이트한다.
4. quality/quality-bar.md를 생성 또는 업데이트한다.
5. workflow/traceability-matrix.md를 생성 또는 업데이트한다.
6. arch/final-architecture.md가 없으면 생성한다.
7. 현재 구현 milestone에 맞는 qa/test-plan-001-*.md와 qa/test-cases-001-*.md가 없으면 생성한다.
8. workflow/STATUS.md에 phase checklist와 구현 readiness 상태를 한국어로 반영한다.
9. workflow/artifact-registry.md를 업데이트한다.
10. reports/progress.md에 이번 harness 보정 내용을 기록한다.

하지 말 것:
- 제품 코드 구현 금지
- platform/project file 수정 금지
- dependency 추가 금지
- schema 생성 금지
- remote push 금지
- Proposed ADR을 owner 승인 없이 Accepted로 변경 금지

응답 형식:
- 수정한 파일
- 현재 상태
- 다음 액션

다음 액션에 ADR/spec/test/final-architecture 검토가 필요하면 Decision brief 또는 핵심 추천안을 1~2줄로 함께 요약해줘.
```

