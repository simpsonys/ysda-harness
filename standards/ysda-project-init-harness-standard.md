# YSDA Project Init Harness Standard v2.8.9

> Greenfield (new project) standard. All shared rules live in **YSDA Harness Common Core v2.8.9** (`ysda-harness-common.md`),
> referenced here as `Common §Cn`. This file holds only init-specific lifecycle. For existing projects use the
> companion `ysda-existing-project-harness-adoption-standard.md`.
> Bootstrap/reference document — not loaded during normal work (Common §C4).

---

## I1. When to use

Initializing a new project from scratch. Establishes traceable structure before product code (Common §C0).
Everything in Common applies; this file adds the greenfield sequence and bootstrap artifact set.

## I2. Minimum bootstrap artifacts

A newly initialized project creates/updates:

```text
AGENTS.md  README.md (placeholder ok)
workflow/STATUS.md  workflow/artifact-registry.md  workflow/ROLES.md  workflow/IO-CONTRACT.md  workflow/traceability-matrix.md
quality/quality-bar.md
reports/progress.md  reports/qna-log.md
doc/
.ysda-harness/   (harness-common.md + harness-mode.md frozen snapshots, agent-created harness-version.json with applied_mode="init", invocation-prompts.md)
```

Source of truth: `AGENTS.md`, `workflow/STATUS.md`, `ROLES.md`, `IO-CONTRACT.md` (Common §C6). `AGENTS.md` must include a compact Runtime Work Cycle section mirrored from Common §C31, including the Artifact Closure Gate (§C9) before commit, so normal owner prompts can remain short. The mirrored block must carry the Common version marker (Common §C4) and the agent must stamp `agents_md_mirror_version` in `harness-version.json` so later upgrades can detect drift. Generate
spec/ADR/task/concept thin skills under `.agents/skills/` pointing back to Common §C7/§C8/§C9/§C10. README
timing per Common §C23. `ysdadev` façade per Common §C25 — create at init unless deferred under Fast MVP (§C15); the new façade must be registry-backed from the start. If the project has meaningful runtime/build/test logs, include the Common §C25 diagnostics commands (`diagnose`, `log collect`, `log stream`, `log summarize`) in the capability registry, with raw transient bundles ignored under `.ysda-harness/run/diagnostics/`. If the project produces downloadable artifacts, apply Common §C29 before push/public release. The agent, not the owner, creates/updates `.ysda-harness/harness-version.json` (Common §C3).

## I3. STATUS dashboard

`workflow/STATUS.md` is the single Korean-first dashboard: 현재 단계, milestone, 구현 가능 여부, 대기 결정, Blocker,
핵심 문서, 다음 액션(+ Decision brief 요약), Checkpoints. When the next action is ADR/spec review, inline the brief
(추천안 / 이유 / 선택) so simple decisions are decidable without opening the full ADR.

```markdown
## 다음 액션
- `ADR-004` 검토 — 추천안: … / 이유: … / 선택: 승인·수정·반려
## Checkpoints (나중에 검토)
- `ADR-CAND-002` (Medium): … → 트리거: 다음 milestone
```

## I4. Greenfield phase flow

```markdown
- [ ] Phase 0 — Harness 초기화 → AGENTS.md, workflow/STATUS.md, .ysda-harness/
- [ ] Phase 1 — 문제/목표 → spec/* (C7), quality/quality-bar.md (C13)
- [ ] Phase 2 — 핵심 결정 → arch/adr-* Proposed→Accepted (C8)
- [ ] Phase 3 — 최종 구조 → arch/final-architecture.md (C27)
- [ ] Phase 4 — 구현 준비성 → tasks/* (C9), qa/test-plan-*, qa/test-cases-* (C16)
- [ ] Phase 5 — 구현 sprint → code + tests + reports/progress.md
- [ ] Phase 6 — 평가/수정 → reports/eval/* (C16), qa/manual-test-checklist.md
- [ ] Phase 7 — release/readiness → release/release-checklist.md + CI/CD/artifact policy when applicable (C29)
```

Don't force this 8-phase shape on a small MVP — use Fast MVP (Common §C15). Optional auto-advance via Phase
Runner (Common §C26). For training/certification/high-risk, expand to a full architecture workflow.

## I5. Implementation entry

Implementation begins only after the Readiness Gate (Common §C17) passes, or under the Fast MVP minimum set
(Common §C15) with deferred gates recorded in STATUS. Trivial work (Common §C15) proceeds with a task only.
During implementation, follow the Runtime Work Cycle mirrored in `AGENTS.md` (Common §C31). Completion commits must pass the Artifact Closure Gate (Common §C9).

## I6. Existing projects

Don't retrofit a legacy repo with this file. Use the companion adoption standard (modes, baseline ADR,
hidden-decision discovery, checkpoints, Scoped slice analysis, ysdadev adoption).


## I7. CI/CD and artifact policy for new projects

New projects should not start with a heavy pipeline. Apply Common §C29 only when the project produces build
artifacts worth downloading or when the owner wants GitHub Actions as a validation gate. Recommended sequence:

```text
local ysdadev build/test works → minimal CI build/test → short-lived CI artifacts → optional rolling latest release → versioned release when real distribution begins
```

Do not add signing secrets, store deployment, or public release publication during initial bootstrap unless the
owner explicitly asks. For Fast MVP, CI/CD can be deferred and recorded in STATUS as a release/readiness gate.

---

## Appendix A. Owner prompts (single source; mirror to `.ysda-harness/invocation-prompts.md`)

### A.1 Init
```text
이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
AGENTS.md에는 짧은 runtime work cycle을 포함해서 이후 작업 prompt가 길어지지 않게 해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘.
ysdadev façade는 처음부터 registry-backed 형태로 구성해주고, 런타임/디바이스 로그 수집이 의미 있다면 log stream을 포함하여 diagnostics 관련 명령어(diagnose, log collect, log stream, log summarize)를 설정해줘. raw diagnostics bundle은 `.ysda-harness/run/diagnostics/` 아래에서 git ignore되게 해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```
Optional when the standard isn't in the repo: `Harness standard: <path> / Local: <path> / Git: <remote> / Purpose: <…>`.

### A.2 Upgrade
```text
현재 프로젝트 harness 상태를 확인하고 canonical 최신본과 버전 비교해서 차이 나는 부분만 보강해줘.
.ysda-harness/, workflow 문서, .gitignore, ysdadev façade를 확인하고, 전체 덮어쓰기 말고 diff만 적용해줘.
제품 기능 변경·push 금지, 결과는 한국어로 compact하게.
```

### A.3 Prepare ysdadev
```text
프로젝트 성격에 맞는 owner-facing ysdadev façade를 준비해줘.
실제 동작하는 command만 devtool.json에 선언·문서화하고, agent가 추측 실행하는 도구가 아니라 owner wrapper로 만들어줘. (Common §C25)
```

### A.4 Prepare before push
```text
push 전에 harness 기준으로 점검해줘. 문서/상태/테스트/ysdadev readiness/.gitignore 누락만 확인하고,
push는 하지 말고 다음 액션만 compact하게.
```

## Changelog
```text
v2.8.9 — new projects inherit the same diagnostics/log stream and registry/list contract.
  I2: new project ysdadev façade must be registry-backed from the start; diagnostics commands include log stream where applicable; raw diagnostics transient bundles ignored.
  Appendix prompts: updated to require registry-backed façade and diagnostics commands list.

v2.8.8 — synced to Common v2.8.8 diagnostics/devtool-list update.
  I2: new projects may include `diagnose` / `log collect` / `log summarize` when meaningful logs exist.
  I2: diagnostics raw bundles must remain transient under ignored `.ysda-harness/run/diagnostics/`.
  Common §C25 now requires `ysdadev list` to render from the execution registry/devtool map.

v2.8.7 — synced to Common v2.8.7 integrity pass.
  updated I2: AGENTS.md runtime mirror must carry the Common version marker (§C4) and stamp `agents_md_mirror_version` in version.json so upgrade drift is detectable.
  Artifact Closure Gate referenced as the single §C9 source; no duplicate checklist.
  init records `applied_mode="init"`, `adoption_depth=null` (§C3).

v2.8.6 — references Common Runtime Work Cycle.
  updated I2/I5: AGENTS.md must mirror Common C31 and implementation must pass Artifact Closure Gate before completion commits.
  owner prompts remain short; process lives in harness runtime docs.

v2.8.5 — aligned with Common v2.8.5 snapshot simplification.
  changed: project-local snapshot is `harness-common.md` + `harness-mode.md`; no default flat bundle.
  clarified: agent creates/updates `.ysda-harness/harness-version.json` during init.
  synced: canonical active files are versionless; Git history carries version history.

v2.8.4 — added I7 CI/CD/artifact policy sequence for new projects; references Common C29.
  keeps only greenfield lifecycle (I1–I7) + short owner prompts.

v2.8.2 — refactored to reference Common Core; this file now holds only greenfield lifecycle + owner prompts.
```
