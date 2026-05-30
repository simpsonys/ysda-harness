# Quickstart

## New project

Use this when starting a new project from zero.

```text
Local: D:\Project\new-project
Git: https://github.com/<owner>/<repo>.git
Purpose: One to five sentences explaining what the project is for.

Harness: D:\Project\YSDAHarness\templates\project_init_harness_standard_v2_4.md

첨부 또는 지정한 Init Harness 기준으로 harness만 초기화해줘.
제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

Expected output:

- `AGENTS.md`
- `workflow/STATUS.md`
- `workflow/artifact-registry.md`
- first `spec/` or `task/`
- first proposed ADR only if a decision is needed

## Existing project retrofit

Use this when a project already has code.

```text
Local: D:\Project\existing-project
Git: https://github.com/<owner>/<repo>.git
Purpose: Current purpose of the existing project.

Harness: D:\Project\YSDAHarness\templates\project_init_harness_standard_v2_4.md

기존 프로젝트에 harness-lite만 적용해줘.
제품 코드는 수정하지 마.
현재 구조를 분석하고 AGENTS.md, workflow/STATUS.md, artifact-registry, current-state, ADR-000 baseline만 생성/보강해줘.
결과는 한국어로 요약해줘.
```

## Implementation goal

After the harness is initialized, switch to goal-first work.

```text
/goal 첫 working version을 build/test 가능한 상태로 완성해줘.
성공 기준은 STATUS와 QA 문서 기준으로 판단하고, scope 확장하지 마.
실제 개인정보/원문 데이터는 repo에 저장하지 마.
remote push는 하지 마.
```

## When to stop adding documents

Implementation may start in Standard mode when these exist:

- `AGENTS.md`
- `workflow/STATUS.md`
- active spec or task
- accepted critical ADRs
- `arch/final-architecture.md`
- `quality/quality-bar.md`
- `qa/test-cases` or `qa/manual-test-checklist.md`

Everything else is optional unless risk requires it.
