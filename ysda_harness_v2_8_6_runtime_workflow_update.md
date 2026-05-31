# YSDA Harness v2.8.6 Runtime Workflow Update

## 결론

이번 이슈는 `owner prompt`를 길게 만드는 문제가 아니라, **harness runtime workflow**에 “작업 종료 절차”를 내장해야 하는 문제다.

따라서 v2.8.6 방향은 다음과 같다.

- Prompt는 짧게 유지한다.
- 상세 절차는 Common에 둔다.
- 다만 Common은 bootstrap reference이므로, 실제 매일 agent가 읽는 `AGENTS.md`에 **Runtime Work Cycle** 요약을 mirror한다.
- Init / Existing standard는 긴 prompt를 늘리지 않고, `AGENTS.md` 생성·갱신 시 해당 workflow를 포함하라는 rule만 둔다.

---

## 1. Classification

### Owner of the rule

**Common**

이유:

- task closure는 신규/기존 프로젝트 모두에 필요한 lifecycle rule이다.
- `tasks/task-*`, `workflow/STATUS.md`, `reports/progress.md`, `git commit`, `compact report`는 모두 Common의 공통 개념이다.
- Existing adoption에서만 발생한 실수처럼 보였지만, greenfield project에서도 동일하게 반복될 수 있다.

### Init / Existing role

**Reference only**

- Init: AGENTS.md 생성 시 Runtime Work Cycle을 포함한다.
- Existing: AGENTS.md 보강 시 Runtime Work Cycle을 포함한다.
- Owner prompt는 길게 늘리지 않는다.

---

## 2. Update strategy

### 잘못된 방향

```text
Owner prompt에 매번 다음 문장을 추가한다:
- commit 전에 task를 열고 DoD를 체크하고 STATUS를 갱신하고 ...
```

문제:

- prompt가 계속 길어진다.
- agent/provider마다 prompt 복붙 부담이 커진다.
- harness가 “문서화된 workflow”가 아니라 “매번 긴 주문서”가 된다.

### 맞는 방향

```text
Common에 Runtime Work Cycle을 정의한다.
AGENTS.md에 짧은 runtime section으로 mirror한다.
Owner prompt는 “현재 harness 기준으로 진행” 정도로 유지한다.
```

---

## 3. Common update

### 3.1 Add to Common §C4 — Bootstrap vs Runtime

Add this paragraph after the existing Bootstrap vs Runtime explanation:

```markdown
Runtime-critical workflow must be mirrored into `AGENTS.md`. The standards remain bootstrap/reference documents, but rules required for every coding session — especially the Runtime Work Cycle (§C31), task closure (§C9), git safety (§C20), and compact output (§C19) — must be summarized in `AGENTS.md` during init/adopt/upgrade. Daily prompts stay short because the agent reads `AGENTS.md`, not the full standard.
```

---

### 3.2 Update Common §C9 — Task rule

Append the following subsection to C9:

```markdown
### Task Closure Gate

Before creating a local commit that claims a task, checkpoint, or milestone is complete, close the linked task artifact first.

Required before commit:

1. Re-open every active `tasks/task-*` file touched or completed by the work.
2. Mark completed DoD/checklist items as checked.
3. Leave incomplete items unchecked, or explicitly mark them Deferred with reason + follow-up checkpoint.
4. Record validation command + PASS/FAIL in the task or linked `reports/progress.md` / `reports/eval/*`.
5. Update `workflow/STATUS.md` after the task state is updated.
6. Stage and inspect changed files before commit; task/status updates must be included when the commit message says complete/resolve/finish/done.

A commit must not claim completion while the linked task still has unchecked required DoD items, unless those items are explicitly deferred with a reason and a follow-up checkpoint.
```

---

### 3.3 Update Common §C19 — Compact Output Contract

Append this bullet to the required output shape:

```markdown
For committed work, include task closure status: active task file, Done / Partial / Deferred, validation command, local commit hash, and push status.
```

---

### 3.4 Add new Common §C31 — Runtime Work Cycle

Add after C30:

```markdown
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

Before local commit:

```text
Update task DoD/status
Update STATUS
Update progress/eval if validation happened
Update artifact-registry / traceability only when new durable artifacts or test mappings were added
Check staged file list
```

Task closure must happen before commit, not after commit/amend.

### 6. Commit locally only when coherent

A commit may be created only when code + docs + task/status agree. No remote push without explicit owner approval.

### 7. Report compactly

Final report follows §C19:

```text
수정한 파일 / 검증 / task closure status / commit hash / push 여부 / 다음 액션
```

Do not paste full diffs, logs, or long restatements unless needed to diagnose a failure.
```

---

### 3.5 Common changelog

Add:

```text
v2.8.6 — added runtime workflow and task closure gate.
  added C31: Runtime Work Cycle mirrored into AGENTS.md so owner prompts stay short.
  updated C4: runtime-critical workflow must be summarized in AGENTS.md, while standards remain bootstrap references.
  updated C9: Task Closure Gate before completion commits.
  updated C19: committed work reports include task closure status.
```

---

## 4. Init standard update

### 4.1 Update I2 — Minimum bootstrap artifacts

Add this sentence after the source-of-truth sentence:

```markdown
`AGENTS.md` must include a compact Runtime Work Cycle section mirrored from Common §C31, including task closure before commit, so normal owner prompts can remain short.
```

### 4.2 Update I5 — Implementation entry

Add:

```markdown
During implementation, follow the Runtime Work Cycle mirrored in `AGENTS.md` (Common §C31). Completion commits must pass the Task Closure Gate (Common §C9).
```

### 4.3 Init owner prompts

No major expansion.

Optional small change to A.1 Init:

```text
이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
AGENTS.md에는 짧은 runtime work cycle을 포함해서 이후 작업 prompt가 길어지지 않게 해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```

If even this is too long, leave A.1 unchanged and rely on I2/I5.

### 4.4 Init changelog

Add:

```text
v2.8.6 — references Common Runtime Work Cycle.
  updated I2/I5: AGENTS.md must mirror Common C31 and implementation must pass Task Closure Gate before completion commits.
  owner prompts remain short; process lives in harness runtime docs.
```

---

## 5. Existing Project Adoption update

### 5.1 Update E4 — Required output (Standard)

Add after the required output block:

```markdown
`AGENTS.md` must include a compact Runtime Work Cycle section mirrored from Common §C31. Existing-project adoption should not rely on long owner prompts for closure discipline; task/status/progress closure must be part of the runtime workflow.
```

### 5.2 Update E13 — Decision rule + owner preflight

Add:

```markdown
When adoption work or follow-up implementation creates a completion commit, apply Common §C31 Runtime Work Cycle and Common §C9 Task Closure Gate before committing. Do not use commit/amend as the normal way to fix stale task state.
```

### 5.3 Existing owner prompts

Do **not** significantly expand A.1/A.2.

Optional one-line addition to A.1 and A.2 only if needed:

```text
AGENTS.md에는 짧은 runtime work cycle을 포함해서 이후 작업 prompt가 길어지지 않게 해줘.
```

Preferred: keep prompts unchanged and let E4/E13 drive generation.

### 5.4 Existing changelog

Add:

```text
v2.8.6 — references Common Runtime Work Cycle.
  updated E4/E13: existing-project adoption must mirror Common C31 into AGENTS.md and apply Task Closure Gate before completion commits.
  owner prompts remain short; process lives in harness runtime docs.
```

---

## 6. AGENTS.md runtime section template

This is the short section that init/adopt/upgrade should place in each project’s `AGENTS.md`.

```markdown
## Runtime Work Cycle

Daily prompts are intentionally short. For normal work, follow this cycle:

1. Read `workflow/STATUS.md` and the active spec/ADR/task before editing.
2. Identify the active unit: task / ADR / checkpoint / bugfix / trivial change.
3. If the work is non-trivial and no task exists, create a task first.
4. Implement only the active unit; do not silently expand scope.
5. Validate using declared `ysdadev` or documented project commands only.
6. Before commit, close artifacts:
   - update task DoD/status,
   - update `workflow/STATUS.md`,
   - update progress/eval/registry/traceability when applicable,
   - inspect staged files.
7. Commit only when code, docs, task, and STATUS agree.
8. Never push without explicit owner approval.
9. Report compactly: changed files / validation / task closure / commit hash / push status / next action.
```

This AGENTS section is the practical guardrail that prevents long repeated owner prompts.

---

## 7. Recommended next instruction to agent

Use this short instruction after updating the harness standard:

```text
Harness v2.8.6 방향으로 업데이트해줘.
Prompt를 길게 만들지 말고, Common에는 Runtime Work Cycle과 Task Closure Gate를 추가하고, Init/Existing은 AGENTS.md에 해당 workflow를 mirror하도록만 보강해줘.
Owner prompts는 가능하면 짧게 유지하고, 결과는 수정 파일 / 핵심 변경 / 다음 액션만 compact하게 보고해줘.
```
