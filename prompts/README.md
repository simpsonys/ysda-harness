# YSDA Harness Reusable Prompts Guide

This directory contains short, reusable prompts for various stages of the YSDA Harness lifecycle. To use them, copy the text or reference the respective prompt files.

## Prompts Directory Map

- **[init-ysda-harness.md](init-ysda-harness.md):** Greenfield project initialization.
- **[adopt-existing-project.md](adopt-existing-project.md):** Harness adoption for pre-existing projects.
- **[upgrade-ysda-harness.md](upgrade-ysda-harness.md):** Compare and upgrade repository harness version.
- **[organize-ysda-harness-repo.md](organize-ysda-harness-repo.md):** Reorganize the canonical repository (this utility).

---

## 1. Greenfield Initialization Prompt

Used when starting a new project from scratch. Establishes the core harness structures first.
```text
이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘.
다운로드 가능한 산출물이 있는 프로젝트면 CI/CD artifact retention 정책도 필요한 최소 수준으로 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```
*Details in [init-ysda-harness.md](init-ysda-harness.md).*

---

## 2. Existing Project Adoption Prompt

Used to retroactively apply harness disciplines (`AGENTS.md`, `STATUS.md`, `ysdadev` façade) into an existing codebase.
```text
이 기존 프로젝트를 현재 YSDA Harness 기준으로 점검하고 필요한 부분만 보강해줘.
제품 코드 변경 없이 workflow, .ysda-harness, .gitignore, owner-facing ysdadev façade, 필요한 경우 CI/CD artifact retention 정책을 프로젝트 성격에 맞게 준비해줘.
결과는 한국어로 compact하게 요약해줘.
```
*Details in [adopt-existing-project.md](adopt-existing-project.md).*

---

## 3. Harness Version Upgrade Prompt

Used to update a repository's harness snapshot to the latest canonical version.
```text
현재 프로젝트 harness 상태를 확인하고 canonical 최신본과 버전 비교해서 차이 나는 부분만 보강해줘.
.ysda-harness/, workflow 문서, .gitignore, ysdadev façade를 확인하고, 전체 덮어쓰기 말고 diff만 적용해줘.
제품 기능 변경·push 금지, 결과는 한국어로 compact하게.
```
*Details in [upgrade-ysda-harness.md](upgrade-ysda-harness.md).*
