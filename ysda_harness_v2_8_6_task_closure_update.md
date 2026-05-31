# YSDA Harness v2.8.6 Update Patch — Task Closure Gate

> Scope: narrow update after MDRelay adoption feedback.
> Primary source of truth: **Common Core**. Init/Existing only reference it in lifecycle prompts/changelog.

## 1. Classification

This update belongs primarily in **`ysda-harness-common.md`**.

Reason:
- Task closure, DoD update, validation recording, STATUS synchronization, and commit consistency are not specific to greenfield init or existing-project adoption.
- They apply to every project once `tasks/task-*.md` exists.
- The existing Common already defines `tasks/task-{nnn}` as the reviewable / committable / rollbackable unit and defines compact commit/report output. This update closes the missing lifecycle rule between validation and commit.

Recommended placement:
- **Common C9**: add `Task Closure Gate`.
- **Common C19**: add final report fields for committed work.
- **Common Changelog**: add v2.8.6 entry.
- **Init / Existing**: only update changelog and owner prompts to reference Common C9 closure gate.

---

## 2. Update `standards/ysda-harness-common.md`

### 2.1 Header version

Change:

```markdown
# YSDA Harness Common Core v2.8.5
```

To:

```markdown
# YSDA Harness Common Core v2.8.6
```

### 2.2 C9 Task rule — append after the existing “No micro-checkpoints.” paragraph

```markdown
### Task Closure Gate

Before creating a local commit that claims a task, checkpoint, or milestone is complete, the agent must re-open every active task file linked to the work and update its lifecycle state.

Required before commit:

1. Mark completed DoD / checklist items as checked.
2. Leave unfinished items unchecked unless they are explicitly deferred.
3. For deferred items, record the reason, follow-up artifact, and trigger.
4. Record validation command + PASS/FAIL in the task file or a linked `reports/progress.md` / `reports/eval/*` entry.
5. Update task status to Done / Completed only when all required DoD items pass.
6. Update `workflow/STATUS.md` after task state is updated, so STATUS and task files do not diverge.
7. Update `workflow/artifact-registry.md`, `workflow/traceability-matrix.md`, or related registry files when the task added or changed tracked artifacts.
8. Run `git diff --cached --name-only` or equivalent before commit and verify that task/status closure documents are staged when the commit claims completion.

A commit message that says `complete`, `resolve`, `finish`, `done`, `fix`, or equivalent must not be created while the linked task still contains unchecked required DoD items, unless those items are explicitly marked deferred with a reason and follow-up checkpoint.

If the agent discovers after commit that task closure state was wrong, amend the local commit before push. If the commit was already pushed, create a follow-up documentation consistency commit instead of rewriting remote history without owner approval.
```

### 2.3 C19 Compact Output Contract — replace the last sentence/paragraph with this expanded version

Current:

```markdown
Default for all agents (override only to diagnose a failure). Omit full diffs/file contents/long logs/unchanged
code/restated project docs/intermediate reasoning. Include: one sentence per change (what/why); validation as
command + PASS/FAIL; on failure, failing command + cause + next action; code refs as path+lines. Passing tasks
≤ 30 lines. Shape: `수정한 파일 / 현재 상태 / 다음 액션`. Don't repeat compliance checklists; mention non-actions only
when owner asked, a stop gate blocked work, or safety/ambiguity requires it.
```

Replace with:

```markdown
Default for all agents (override only to diagnose a failure). Omit full diffs/file contents/long logs/unchanged
code/restated project docs/intermediate reasoning. Include: one sentence per change (what/why); validation as
command + PASS/FAIL; on failure, failing command + cause + next action; code refs as path+lines. Passing tasks
≤ 30 lines. Shape: `수정한 파일 / 현재 상태 / 다음 액션`. Don't repeat compliance checklists; mention non-actions only
when owner asked, a stop gate blocked work, or safety/ambiguity requires it.

For committed work, also include task closure status:
- active task file
- Done / Partial / Deferred
- validation command
- local commit hash
- push status
- any deferred DoD item and its follow-up trigger

Never report `All Completed`, `완료`, or equivalent if the linked task file still has unchecked required DoD items that are not explicitly deferred.
```

### 2.4 Changelog — add entry above v2.8.5

```markdown
v2.8.6 — added Task Closure Gate and commit/report consistency.
  added C9: before a completion commit, agents must re-open linked task files, update DoD/checklist state, record validation, sync STATUS, and stage closure docs.
  updated C19: committed-work reports must include task closure status, validation command, commit hash, push status, and deferred DoD items if any.
  clarified: completion-style commit messages must not be created while required task DoD remains unchecked unless explicitly deferred.
```

---

## 3. Update `standards/ysda-project-init-harness-standard.md`

### 3.1 Header version

Change:

```markdown
# YSDA Project Init Harness Standard v2.8.5
```

To:

```markdown
# YSDA Project Init Harness Standard v2.8.6
```

### 3.2 I5 Implementation entry — append one sentence

Append to the end of I5:

```markdown
Before any local commit that completes an implementation task, apply Common §C9 Task Closure Gate: update the linked task DoD/status first, then update STATUS, then commit.
```

### 3.3 Appendix A.4 Prepare before push — replace prompt

Current:

```text
push 전에 harness 기준으로 점검해줘. 문서/상태/테스트/ysdadev readiness/.gitignore 누락만 확인하고,
push는 하지 말고 다음 액션만 compact하게.
```

Replace with:

```text
push 전에 harness 기준으로 점검해줘. 문서/상태/테스트/ysdadev readiness/.gitignore 누락을 확인하고,
Common §C9 Task Closure Gate 기준으로 완료 커밋의 task DoD/status와 workflow/STATUS.md가 일치하는지도 확인해줘.
push는 하지 말고 다음 액션만 compact하게.
```

### 3.4 Changelog — add entry above v2.8.5

```text
v2.8.6 — references Common C9 Task Closure Gate before implementation completion commits and push readiness checks.
```

---

## 4. Update `standards/ysda-existing-project-harness-adoption-standard.md`

### 4.1 Header version

Change:

```markdown
# YSDA Existing Project Harness Adoption Standard v2.8.5
```

To:

```markdown
# YSDA Existing Project Harness Adoption Standard v2.8.6
```

### 4.2 E13 Decision rule + owner preflight — append one sentence

Append after the existing preflight paragraph:

```markdown
When adoption work creates or resolves a task/checkpoint/debt item and makes a local commit, apply Common §C9 Task Closure Gate before the commit: update linked task DoD/status, deferred items, validation result, STATUS, and staged closure docs.
```

### 4.3 Appendix A.1 Adopt — short default — replace prompt

Current:

```text
이 기존 프로젝트를 현재 YSDA Harness 기준으로 점검하고 필요한 부분만 보강해줘.
제품 코드 변경 없이 workflow, .ysda-harness, .gitignore, owner-facing ysdadev façade, 필요한 경우 CI/CD artifact retention 정책을 프로젝트 성격에 맞게 준비해줘.
결과는 한국어로 compact하게 요약해줘.
```

Replace with:

```text
이 기존 프로젝트를 현재 YSDA Harness 기준으로 점검하고 필요한 부분만 보강해줘.
제품 코드 변경 없이 workflow, .ysda-harness, .gitignore, owner-facing ysdadev façade, 필요한 경우 CI/CD artifact retention 정책을 프로젝트 성격에 맞게 준비해줘.
작업 완료 커밋을 만들 경우 Common §C9 Task Closure Gate를 적용해서 linked task DoD/status와 workflow/STATUS.md를 먼저 일치시켜줘.
결과는 한국어로 compact하게 요약해줘.
```

### 4.4 Appendix A.2 Adopt — strict / audit mode — replace last sentence

Current ending:

```text
결과는 한국어로 compact하게(수정 파일 / 현재 상태 / 발견 문제 / ADR 후보 / Checkpoints / 다음 액션).
```

Replace with:

```text
작업 완료 커밋을 만들 경우 Common §C9 Task Closure Gate를 적용해서 linked task DoD/status, validation, STATUS, staged closure docs를 먼저 확인.
결과는 한국어로 compact하게(수정 파일 / 현재 상태 / 발견 문제 / ADR 후보 / Checkpoints / Task closure / 다음 액션).
```

### 4.5 Changelog — add entry above v2.8.5

```text
v2.8.6 — references Common C9 Task Closure Gate for adoption commits and prompt outputs.
  clarified: existing-project adoption must not create completion commits while linked task/checkpoint/debt closure state is stale.
```

---

## 5. Optional AGENTS.md runtime snippet

Add this to project `AGENTS.md` or provider adapter if agents keep missing task closure:

```markdown
## Task closure before commit

Before a commit that claims completion:
1. Re-open linked `tasks/task-*.md`.
2. Update DoD/checklist `[x]` / `[ ]` based on actual validation.
3. Mark partial/deferred items explicitly with reason and trigger.
4. Sync `workflow/STATUS.md`.
5. Update registries/traceability if artifacts changed.
6. Verify staged files include task/status closure docs.
7. Commit only after the task state matches the commit message.

Do not report “All Completed” if the linked task still has unchecked required DoD items.
```

---

## 6. Recommended commit message

```text
chore: add task closure gate to harness standard
```

Suggested commit body:

```text
- Add Common C9 Task Closure Gate to require DoD/status/validation updates before completion commits
- Update Common C19 committed-work report contract
- Reference closure gate from init and existing adoption prompts
- Prevent stale task files after local commit/amend workflows
```
