# YSDA Existing Project Harness Adoption Standard v2.1

> Companion to `YSDA Project Init Harness Standard v2.7`. Use that for greenfield; use this to bring an existing project — or a slice of a large one — under the harness without turning maintenance into a multi-day documentation project.
> Core idea: First understand and stabilize what exists. Record important decisions and hidden risks as reviewable artifacts. Do not block ordinary development on every legacy issue.
> Consolidates v1.0 + v1.1 (discovery / checkpoint / promotion) + v2.0 (init v2.6 sync + Scoped mode for large/company projects) + v2.1 (init v2.7 sync: baseline ADR filename fix, Fast MVP alignment, capture noise control, DevTool non-orchestration stance).

---

## 0. Purpose

Apply the harness to code that already has history, structure, and undocumented decisions. The first goal is **visibility, not refactoring.** This is the primary mode for company work and for projects predating the AGENTS.md era (e.g. finance dashboards, trackers, early tools).

Two situations:

- **You own the whole repo** → modes Lite / Standard / Audit / Full (§3).
- **You analyze part of a large project you may not own** → mode Scoped (§3, §18). This is the common company case.

---

## 1. When to use

- Introduce `AGENTS.md`, `workflow/STATUS.md`, ADR, QA, maintenance rules into an existing repo.
- Understand current architecture before changing it.
- Discover hidden structural problems or missing decisions.
- Identify candidate ADRs without forcing every legacy issue into a blocking gate.
- Analyze a subsystem of a large codebase and hand off a shareable analysis bundle.

Do not use this as a full rewrite plan.

## 2. Main principle

```text
Understand current state → install lightweight harness (or sidecar)
→ identify risky decisions and legacy debt → mark blocking vs checkpoint
→ continue with better guardrails
```

Anti-pattern (forbidden):

```text
Scan repo → discover many issues → create many ADRs → block everything until solved
```

That turns the harness into a burden.

---

## 3. Adoption modes

Choose the smallest mode that gives enough control.

| Mode | Use when | Required artifacts | Blocking |
|---|---|---|---|
| Lite | small utility, mostly working, personal tool | `AGENTS.md`, `workflow/STATUS.md`, `doc/current-state.md`, `.gitignore` review | minimal |
| Standard | actively maintained personal project | Lite + `arch/adr-000-existing-architecture-baseline.md`, `arch/current-architecture.md`, `quality/quality-bar.md`, `qa/manual-test-checklist.md`, `reports/qna-log.md` | current-risk blockers only |
| Audit | messy/risky, not ready to refactor | Standard + `arch/legacy-architecture-review.md`, `workflow/adr-candidates.md`, `quality/technical-debt-register.md`, `maintenance/repo-hygiene-report.md` | none by default |
| **Scoped** | analyze a slice of a large project, possibly not owned, possibly no commit rights (company work) | sidecar bundle (§18); host repo unchanged | none (analysis only) |
| Full | certification, course, company design review, public template | traceability, final architecture, eval reports, release checklist | explicit owner approval |

Default for owned personal projects: **Standard.** Use **Audit** when structural risks are unknown. Use **Scoped** for large/company codebases or partial analysis.

## 4. Runtime context rule

This standard is a bootstrap/reference document (same as init §1). During normal work read only `AGENTS.md`, `workflow/STATUS.md`, the active task/spec/ADR/QA file, and relevant source. Read the full standard only when adopting, upgrading, or doing an explicit audit.

## 5. Required output structure

Standard mode (owned repo), create/update only these first:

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
reports/qna-log.md
```

Audit mode adds: `arch/legacy-architecture-review.md`, `workflow/adr-candidates.md`, `quality/technical-debt-register.md`, `maintenance/repo-hygiene-report.md`.

Scoped mode uses a sidecar bundle (§18), not host-repo files.

Do not create `spec/`, `qa/test-cases-*`, `traceability-matrix`, or `final-architecture.md` unless the next milestone needs them. For low-blast-radius personal MVP continuation, use the init §21.1 Fast MVP exception and record deferred gates in STATUS rather than blocking adoption.

## 6. Folder namespace

Canonical folders match init §0.2 (`workflow/`, `arch/`, `spec/`, `doc/`, `quality/`, `qa/`, `reports/`, `maintenance/`, `release/`). Default doc namespace is `doc/` (not `docs/`). For Scoped mode, all output goes to a sidecar location, never the host repo root.

---

## 7. Existing architecture baseline ADR

Always create `arch/adr-000-existing-architecture-baseline.md` (Standard+). This records what exists, not a new decision.

```markdown
# ADR-000 Existing Architecture Baseline
Status: Accepted
Date: YYYY-MM-DD

## Decision brief
Recommended: Treat current architecture as the baseline until a future ADR changes it.
Why: Working code already exists. Adoption should not rewrite history or force refactoring.
Owner action: Use as the starting point for future changes.

## Current baseline
- Language/platform / Build / UI / Storage / External deps / Deployment:

## Known uncertainty
- Original rationale may be undocumented; some decisions may be accidental or tool-generated.
- New ADRs only when a change affects architecture, data safety, deployment, privacy, or rollback.

## Consequences
- The existing structure is treated as current truth, not as ideal.
- Future improvements are incremental and documented.
```

## 8. Legacy issue classification

Classify discovered problems; do not turn everything into an ADR.

| Type | Meaning | Blocking? | Where |
|---|---|---|---|
| Active blocker | breaks build/test/data safety now | yes | `workflow/STATUS.md` |
| Missing decision | undocumented architectural decision | maybe | `workflow/adr-candidates.md` |
| Structural debt | awkward but working architecture | no by default | `arch/legacy-architecture-review.md` |
| Technical debt | code/build/test quality issue | no by default | `quality/technical-debt-register.md` |
| Repo hygiene | `.gitignore`, binaries, secrets, cache | commit gate only | `maintenance/repo-hygiene-report.md` |
| UX debt | usability issue | no by default | STATUS or backlog |

Only these block implementation: data-loss risk, privacy/security leak, build cannot run, test cannot run for active milestone, irreversible migration/schema change without ADR, remote push/public release with unreviewed sensitive files. Everything else is a checkpoint (§12), not a gate.

## 9. Hidden decision discovery checklist

The engine for surfacing "decisions you didn't know you'd made." Run these lenses (read-only; discover, don't fix):

| # | Lens | Find | Often hides in |
|---|---|---|---|
| 1 | Storage / schema | format, schema, versioning | JSON shape, file vs DB, missing migration |
| 2 | Sync / merge / conflict | multi-device/cloud conflict handling | implicit last-write-wins, no merge strategy |
| 3 | Encoding / line ending | charset, newlines | CP949 vs UTF-8, CRLF vs LF |
| 4 | Error / failure mode | behavior on failure | silent fail, partial write, no retry |
| 5 | Concurrency / session | concurrent / multi-agent | no lock, state race |
| 6 | Auth / secrets | credential location | plaintext key in repo, undocumented env deps |
| 7 | Data lifecycle | create/update/delete/export/archive/recover | no recovery path after delete |
| 8 | External dependency | quota, breaking change, offline | implicit availability assumption |
| 9 | Build/deploy reproducibility | env deps, hidden local state | localhost vs deploy behavior diff |
| 10 | Privacy boundary | real data in repo/log | committed sensitive data |
| 11 | Rollback / migration | reversal path | irreversible change, undefined migration |

Found implicit decision → `workflow/adr-candidates.md` (decision) or `quality/technical-debt-register.md` (quality). Default blocking = No. Cap: max 5 ADR candidates per run (§10); list extras in a backlog without expanding.

## 10. ADR candidate rule + promotion

Max 5 candidates per adoption run; max 3 alternatives each; each has Priority (High/Medium/Low) and Blocking (default No) and why-it-matters. Use `workflow/adr-candidates.md`.

```markdown
# ADR Candidates
| ID | Candidate decision | Priority | Blocking | Why it matters |
|---|---|---:|---:|---|
| ADR-CAND-001 | … | Medium | No | … |

## ADR-CAND-001 — <title>
Recommended next step / Why / Blocking: No
Alternatives: A current | B incremental | C redesign (pros/cons)
Suggested timing: Now / Next milestone / Later
```

Promotion: `ADR-CAND-xxx` is a proposal, not a numbered decision (`ADR-000` is the baseline). When the owner approves a candidate → allocate `arch/adr-{nnn}` = `max + 1`, `Proposed → Accepted`, and adopt the init v2.6 §11.2 format (**Decision drivers + 대안×driver 매트릭스**). Link the promoted ADR back in `adr-candidates.md`. No ID reuse/renumber; candidate and ADR IDs are separate namespaces.

## 11. Technical debt register

```text
quality/technical-debt-register.md
```

| ID | Area | Issue | Risk | Suggested checkpoint | Blocking |
|---|---|---|---|---|---|
| DEBT-001 | Build | … | Medium | before next release | No |

Max 10 items per run. Do not block development on old debt unless it affects the active milestone. If a debt item needs a decision, link it to `adr-candidates.md`. Not a guilt list.

## 12. Checkpoint mechanism

A checkpoint is a deferred decision/debt revisited at a defined trigger, not now. Store in `adr-candidates.md` / `technical-debt-register.md` (no new files), but surface a single glance queue in `workflow/STATUS.md`:

```markdown
## Checkpoints (나중에 검토)
- `ADR-CAND-002` (Medium): <한 줄> → 트리거: 다음 milestone
- `DEBT-003` (Low): <한 줄> → 트리거: 해당 영역 수정 시
```

Review triggers (not time-based nagging): next milestone start, before release, when touching the affected area, or owner-initiated. A checkpoint never blocks the current milestone unless it rises to an active blocker (§8).

## 13. Current architecture document

```text
arch/current-architecture.md
```

A snapshot, not a redesign. Include: one-line summary, runtime flow, **sync/main flows**, key modules/directories, data flow, build/test/run commands, external dependencies, known assumptions, known risks. Mermaid when useful. This is where a former `project_map`'s structure + flows live (history → `reports/progress.md`; status → `workflow/STATUS.md`). Do not over-describe implementation details.

## 14. Quality bar for existing projects

```text
quality/quality-bar.md
```

5–7 items. Categories: Data Safety, Privacy, Testability, Recoverability, Maintainability, Observability, Simplicity. Measurable reference: init v2.7 §17.1 (non-blocking).

## 15. Knowledge capture

- **Concept docs (init §13):** when the owner asks a reusable project concept/tech question during adoption (frequent: "왜 이렇게 돼 있나"), answer in Korean + persist to `doc/{title}.md` + register. Especially persist explanations of hidden decisions found in §9.
- **Q&A log (init §14):** `reports/qna-log.md` append-only; log adoption Q&A and rationale only when it helps future project work. Promote to doc/ADR. Exclude trivial command/syntax, one-off debugging chatter, generic AI questions, external research that does not affect this project, and off-project questions (separate AI chat). Per adoption session, normally add ≤ 5 qna-log entries.

## 16. Repo hygiene

Before the first commit after adoption, check `.gitignore`, build outputs, cache, local tools, screenshots, private data, secrets, generated binaries, old temp files. Report suspicious files first; do not delete blindly. Record `maintenance/repo-hygiene-report.md` if needed.

## 17. README adoption

Do not write a large README before understanding the project. Timing: current-state → baseline ADR → current-architecture → quality-bar → README. README is a map (relative links to STATUS, artifact-registry, current-architecture, baseline ADR, quality-bar, manual checklist, debt register, adr-candidates), not a duplicated design doc.

---

## 18. Scoped mode — large project / company slice

For analyzing part of a large codebase you may not own, cannot restructure, and may not be able to commit to. Output is a **shareable analysis bundle**, not host-repo files.

**Step 1 — Scope boundary first (`scope.md`).** Before reading code, define: the question being answered; in-scope directories/modules/files; explicit out-of-scope; what you will NOT read. For large repos, identify entry points and follow only the dependency graph within scope. This controls token cost and keeps the analysis focused — you cannot and must not read everything.

**Step 2 — Sidecar output.** All artifacts live in your own analysis workspace, never injected into the host repo root and never as new top-level folders in code you don't own:

```text
analysis/<slice-name>/
  scope.md                 # question, in/out of scope, what not to read
  current-architecture.md  # the slice only (§13 shape)
  adr-candidates.md        # max 5 (§10)
  risk-register.md         # debt + risks, scoped (§11)
  open-questions.md        # what could not be determined
  qna-log.md               # §15
```

**Step 3 — Read-only / no-commit default.** Do not restructure, do not add folders to the host repo. If commits are allowed, branch/fork + explicit approval only.

**Step 4 — Confidentiality (§19).** Company code: do not copy code out of the host, do not send to external services without approval, redact identifiers/secrets in the bundle, respect what may leave the environment.

**Step 5 — Scoped discovery.** Run §9 lenses bounded to the slice, plus boundary lenses specific to working inside a larger system:

- External contracts/interfaces the slice exposes to and consumes from the rest of the system.
- Ownership boundaries (who owns this code; what you may/may not change).
- Assumptions the slice makes about the rest of the system.
- Blast radius / coupling: what breaks elsewhere if this slice changes.

**Step 6 — Shareable deliverable.** The bundle is self-contained so a colleague can read it without your context. Analyze and hand off; do not attempt fixes. Caps still apply (5 ADR candidates, 10 debt items). Unknowns go to `open-questions.md` rather than being guessed.

---

## 19. Safety: external data + confidentiality gate

(Aligns init v2.6 §25.1.)

- Real user/company data and source are not interchangeable. Do not copy host data/code into your own repo or external services without approval.
- Audit tools are read-only and take the path/scope as an explicit argument (no auto-discovery, no full-monorepo scan).
- Any migration/mutation: dry-run first, backup-first, explicit approval phrase, owner's direct execution. A read-only approval does not authorize apply.
- Redact private/identifying data in all deliverables and examples.

## 20. Execution discipline (shared with init harness)

- **Compact Output Contract (init §24):** no full diffs/file contents/long logs/restated docs; validation = command + PASS/FAIL; on failure, failing command + cause + next action; passing reports ≤ 30 lines. Critical for large-repo analysis where output can balloon.
- **Code Assist Mode routing (init §30.5):** route model/effort by risk. Adoption/audit/scoped analysis is usually read-heavy → prefer a broad-context analysis model in read-only/Plan Mode; switch to an implementation model only when an approved fix begins.
- **DevTool audit contract (init §31):** prefer read-only audit commands (`status`, `check`, `diff-summary`) with the standard safety semantics; do not run destructive or migration commands as validation. Do not use adoption as a reason to create or mandate a unified cross-project orchestrator; record the project-local commands/adapters that exist and align vocabulary opportunistically.

## 21. Decision rule after adoption

```text
If the current milestone can continue safely → continue with AGENTS.md + STATUS.md
Else if there is an active blocker → resolve it first
Else if legacy debt exists → record as checkpoint (§12) and continue
```

Do not pause the project because the audit found old problems. The harness creates clarity, not paralysis.

## 22. User-facing response and owner checkpoint

Responses Korean-first; technical tokens in English. Use `수정한 파일 / 현재 상태 / 다음 액션`; separate active blockers from later checkpoints. For ADR review, include the Decision brief summary (추천안 / 이유 / 선택).

Before running, answer:

```text
Project / slice:
Purpose / question:
Mode: Lite / Standard / Audit / Scoped / Full
Owned repo? (Scoped: often No)
Can code be modified? No by default
Can dependencies change? No by default
Can remote push happen? No
Legacy debt blocking? No unless active risk
```

---

## Appendix A. Standard adoption prompt (owned repo)

```text
Prompt: Apply YSDA Harness — Existing Project (Standard)

기존 프로젝트에 YSDA Harness를 적용해줘. 제품 코드는 수정하지 말고, 현재 구조를 먼저 이해한 뒤 harness 산출물만 보강해줘.

먼저 읽을 것: README, build/config 파일, source tree 개요, 기존 docs, git status.

해야 할 일:
1. 제품 코드/설정/스키마 수정 금지. 문서만 생성·갱신.
2. 생성/갱신: AGENTS.md, workflow/STATUS.md, workflow/artifact-registry.md, doc/current-state.md,
   arch/adr-000-existing-architecture-baseline.md, arch/current-architecture.md(runtime/sync/주요 흐름 + Mermaid),
   quality/quality-bar.md, qa/manual-test-checklist.md, reports/progress.md, reports/qna-log.md.
3. §9 11개 렌즈로 숨은 결정/문제 발굴 → workflow/adr-candidates.md (최대 5개, Priority/Blocking, 기본 Blocking=No).
4. legacy/technical debt는 active blocker가 아니면 STATUS의 "## Checkpoints (나중에 검토)"로, 트리거 명시.
5. 개념 질문은 reusable/project-relevant일 때만 doc/{title}.md로 남김. qna-log는 session당 보통 5개 이하.
6. 낮은 blast-radius 개인 MVP는 init §21.1 Fast MVP exception을 적용할 수 있고, deferred gate와 trigger를 STATUS에 명시.

하지 말 것: 코드/설정/스키마 수정, dependency 추가, migration/삭제, remote push, ADR 5개 초과 확장,
legacy debt로 작업 무기한 block, 통합 cross-project DevTool/orchestrator 생성, 실데이터 열람·복사·반영(예시는 redact).

응답 형식(한국어, §24 적용): 수정한 파일 / 현재 상태 / 발견한 구조적 문제 / ADR 후보(Priority·Blocking) / Checkpoints / 다음 액션(blocker와 checkpoint 분리).
```

## Appendix B. Scoped analysis prompt (large / company project slice)

```text
Prompt: Scoped Analysis — Large Project Slice (read-only, sidecar)

거대 코드베이스의 일부분을 분석한다. host repo는 수정·재구성하지 않는다. 결과는 별도 sidecar 번들로 만든다.

분석 대상(slice): <서브시스템/모듈/디렉토리/버그 도메인>
답할 질문: <한 줄>
출력 위치: analysis/<slice-name>/   (host repo 루트에 절대 파일 생성 금지)

규칙:
1. 먼저 scope.md 작성: 답할 질문, in-scope 경로, 명시적 out-of-scope, "읽지 않을 것". 전체 monorepo 스캔 금지 — 진입점에서 의존 그래프만 따라간다.
2. read-only. commit·push·재구성·폴더 추가 금지. (commit 허용 시 branch/fork + 명시 승인만)
3. 기밀: host 코드를 외부로 복사·전송 금지. 산출물에서 식별자/secret redact.
4. §9 렌즈 + 경계 렌즈(외부 contract/interface, ownership, 시스템 가정, blast radius)로 발굴.
5. 산출물(동료가 내 맥락 없이 읽을 수 있게 self-contained):
   scope.md / current-architecture.md(slice) / adr-candidates.md(최대 5) / risk-register.md(최대 10) / open-questions.md / qna-log.md
6. 고치지 말고 분석·핸드오프. 모르는 건 open-questions.md에.

응답 형식(한국어, §24 적용): scope 요약 / 발견한 구조·결정 / ADR 후보 / 주요 리스크 / 미해결 질문 / 권장 다음 액션.
```

---

## Changelog

```text
v2.1 — sync with init v2.7 execution-friction tuning.
  changed: baseline ADR filename normalized to `arch/adr-000-existing-architecture-baseline.md` everywhere.
  added: Fast MVP alignment for low-blast-radius personal project continuation.
  upgraded: knowledge capture/qna-log noise cap and project-relevance rule.
  changed: DevTool guidance explicitly avoids creating a unified cross-project orchestrator during adoption.

v2.0 (consolidated) — merge v1.0 + v1.1 + init-v2.6 sync; add Scoped mode.
  added: §18 Scoped mode (large/company slice, sidecar bundle, scope-first, boundary lenses),
         §19 confidentiality gate, §20 execution discipline (compact output / code-assist routing / devtool audit),
         Appendix B scoped analysis prompt.
  from v1.1: §9 discovery checklist, §10 candidate→ADR promotion & ID, §12 checkpoint mechanism,
             §15 concept capture + qna-log, project_map decomposition (now §13).
  fixed: docs/→doc/, version refs to init v2.6, terminology aligned to init standard.
```
