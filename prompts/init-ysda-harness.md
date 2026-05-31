# YSDA Harness Greenfield Init Prompt

Use this prompt to bootstrap a brand new project.

## Standard Prompt

```text
이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘. 다운로드 가능한 산출물이 있는 프로젝트면 CI/CD artifact retention 정책도 필요한 최소 수준으로 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```

## Prompt with explicit variables (if outside repo)

```text
Harness standard: <path-to-ysda-harness>/standards/ysda-project-init-harness-standard.md
Local: <project-local-path>
Git: <git-remote-or-none>
Purpose: <project-purpose>

이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘. 다운로드 가능한 산출물이 있는 프로젝트면 CI/CD artifact retention 정책도 필요한 최소 수준으로 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```
