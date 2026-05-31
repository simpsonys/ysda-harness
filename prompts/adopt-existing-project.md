# YSDA 하네스 기존 프로젝트 도입 프롬프트 (Adoption Prompt)

이미 개발이 상당 부분 완료된 기존 코드베이스(Brownfield)에 하네스 규격과 `ysdadev` Façade를 이식할 때 사용하는 AI 입력용 프롬프트입니다.

---

## 1. 기본 도입 프롬프트 (Standard Mode)

프로젝트 코드 수정 없이, 순수하게 가시성과 통제 래퍼만 구축하고 일상 개발 단계로 진입할 때 가장 권장하는 프롬프트입니다.

```text
이 기존 프로젝트를 현재 YSDA Harness 기준으로 점검하고 필요한 부분만 보강해줘.
AGENTS.md에는 짧은 runtime work cycle을 포함해서 이후 작업 prompt가 길어지지 않게 해줘.
제품 코드 변경 없이 workflow, .ysda-harness, .gitignore, owner-facing ysdadev façade, 필요한 경우 CI/CD artifact retention 정책을 프로젝트 성격에 맞게 준비해줘.
결과는 한국어로 compact하게 요약해줘.
```

---

## 2. 정밀 감사 및 분석 프롬프트 (Strict / Audit Mode)

코드베이스의 레거시 부채가 심각하거나 숨겨진 의사결정(Hidden Decisions)을 면밀히 발굴하여 `adr-candidates` 백로그를 구성하고 싶을 때 사용합니다.

```text
이 기존 프로젝트를 현재 YSDA Harness 기준으로 점검하고 필요한 부분만 보강해줘. 제품 코드 수정 금지.
AGENTS.md에는 짧은 runtime work cycle을 포함해서 이후 작업 prompt가 길어지지 않게 해줘.
현재 구조를 먼저 이해(§E5/E12)하고, §E7 11개 렌즈로 숨은 결정 발굴 → adr-candidates(최대 5, 기본 Blocking=No).
기존 devtool은 다시 짜지 말고 ysdadev로 매핑(§E11). CI/CD/릴리즈 산출물이 있으면 retention/release 정책은 Common §C29에 맞춰 점검. global ysdadev에 의존하지 말고 project-local wrapper만 사용.
legacy debt는 active blocker가 아니면 Checkpoint(§E9). dependency 추가·migration·push 금지.
결과는 한국어로 compact하게(수정 파일 / 현재 상태 / 발견 문제 / ADR 후보 / Checkpoints / 다음 액션).
```

---

## 3. 거대 Monorepo 부문 분석 프롬프트 (Scoped Analysis Mode)

내가 소유하지 않았거나 함부로 코드를 건드릴 수 없는 거대 monorepo의 특정 서브모듈/슬라이스 영역만 격리 분석하여 보고서(Sidecar bundle)를 얻고 싶을 때 사용합니다.

```text
거대 코드베이스의 일부분을 분석한다. host repo는 수정·재구성·push 금지. 결과는 analysis/<slice>/ sidecar로만.
1) scope.md 먼저: 질문, in/out-of-scope, "읽지 않을 것" — monorepo 전체 스캔 금지, in-scope 의존 그래프만.
2) read-only. 기밀: host 코드 외부 반출 금지, 산출물 redact(Common §C20).
3) §E7 렌즈 + 경계 렌즈(contract/ownership/가정/blast radius)로 발굴.
4) 산출물(self-contained): scope / current-architecture(slice) / adr-candidates(≤5) / risk-register(≤10) / open-questions / qna-log.
고치지 말고 분석·핸드오프. 한국어 compact 요약.
```
