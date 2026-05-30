# Reusable Prompts

## New project init

```text
Local: <project-local-path>
Git: <git-remote-or-none>
Purpose: <project-purpose>

Harness: <path-to>/templates/project_init_harness_standard_v2_4.md

첨부 또는 지정한 Init Harness 기준으로 harness만 초기화해줘.
제품 코드는 아직 구현하지 말고, 결과는 한국어로 요약해줘.
```

## Existing project retrofit

```text
Local: <existing-project-path>
Git: <git-remote-or-none>
Purpose: <current-project-purpose>

Harness: <path-to>/templates/project_init_harness_standard_v2_4.md

기존 프로젝트에 harness-lite를 적용해줘.
제품 코드는 수정하지 마.
현재 상태를 분석하고 AGENTS.md, workflow/STATUS.md, artifact-registry, current-state, ADR-000 baseline만 생성/보강해줘.
결과는 한국어로 요약해줘.
```

## Goal-first implementation

```text
/goal <task-name>을 build/test 가능한 working version으로 완성해줘.
성공 기준은 STATUS와 QA 문서 기준으로 판단해줘.
scope 확장하지 마.
실제 개인정보/원문 데이터는 repo에 저장하지 마.
remote push는 하지 마.
```

## Stop documentation expansion

```text
이제 설계 산출물 확장을 멈추고 Standard mode 기준으로 구현 readiness만 확인해줘.
필수 산출물이 준비됐으면 구현 시작 가능 상태로 STATUS만 업데이트해줘.
제품 코드는 아직 수정하지 마.
```
