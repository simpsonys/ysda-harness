# YSDA Harness Revision Review — 2026-05-30

## 1. 결론

이번 개정은 외부의 새로운 방법론으로 기존 방식을 갈아엎는 것이 아니라, 그동안 직접 프로젝트를 진행하면서 얻은 노하우를 정리·표준화하는 작업으로 보는 것이 맞다.

기존에 사용하던 `project_map`, `history.md`, `AIHistory`, prompt trace, token-saving DevTool, provider-specific instruction은 이미 지금의 harness 용어로 말하면 runtime context, skill, agent I/O, ADR, traceability에 해당하는 방향으로 발전하고 있었다.

따라서 올바른 방향은 “기존 것을 버리고 새 체계를 도입”하는 것이 아니라, 다음과 같이 정리하는 것이다.

- 이름과 위치를 표준화한다.
- 중복되는 문서를 줄인다.
- 실제 재개 가능성, 의사결정 품질, context switching 절감에 도움이 되는 것만 남긴다.
- 작은 작업까지 enterprise process처럼 무겁게 만들지 않는다.

## 2. 왜 이번 개정이 필요한가

이번 개정은 프로젝트 포트폴리오에 서로 다른 세대의 workflow가 누적되었기 때문에 필요하다.

- 초기 프로젝트는 `project_map`, `history.md`, `AIHistory` 중심이었다.
- 이후 프로젝트는 `AGENTS.md`, `workflow/STATUS.md`, ADR, quality bar, manual test, prompt file을 사용하기 시작했다.
- VILA, InkNote, FORA, MYOT, Publisher, KakaoCapture 등은 시작 시점이 달라 harness 적용 수준이 서로 다르다.
- AI provider를 바꿀 때마다 context switching 비용이 반복적으로 발생했다.
- token saving을 위해 만든 DevTool과 helper script는, 지금 보면 provider-native skill / agent workflow와 유사한 역할을 하고 있었다.
- harness 교육을 통해, 사용자가 독자적으로 고민해 온 방향이 고립된 개인 취향이 아니라 AI-assisted development의 일반적인 수렴 방향과 비슷하다는 점이 확인되었다.

즉, 이번 개정은 “남의 떡이 커 보여서 새 방법론을 따라가는 것”이 아니라, 이미 해오던 방식을 더 일반적인 언어와 구조로 정리하는 것이다.

## 3. 좋아지는 점

### 3.1 프로젝트 간 연속성이 좋아진다

공통 구조가 생기면 오래된 프로젝트를 다시 열 때, 다른 AI provider로 작업을 넘길 때, 여러 프로젝트의 상태를 비교할 때 훨씬 편해진다.

예전에는 프로젝트마다 다음 문서가 제각각이었다.

- project map
- history
- AIHistory
- prompt file
- provider별 instruction
- DevTool 사용법

이제는 대체로 다음 위치로 정리된다.

- 현재 상태: `workflow/STATUS.md`
- 구조와 주요 흐름: `arch/current-architecture.md`
- 진행 이력: `reports/progress.md`
- 결정 후보: `workflow/adr-candidates.md`
- 확정 결정: `arch/adr-*.md`
- 품질 기준: `quality/quality-bar.md`
- 수동 검증: `qa/manual-test-checklist.md`

### 3.2 숨은 결정이 휘발되지 않는다

실제로 개인 프로젝트에서 가장 위험한 것은 코드 자체보다 “왜 이렇게 했는지 모르는 결정”이다.

특히 다음 영역은 시간이 지나면 원인을 잃기 쉽다.

- storage / schema
- sync / merge / conflict
- encoding / line ending
- failure mode
- concurrency
- auth / secrets
- data lifecycle
- external dependency
- build / deploy reproducibility
- privacy boundary
- rollback / migration

이번 harness는 이런 항목을 hidden decision discovery lens로 명시한다. 이것은 기존 프로젝트의 교훈을 휘발시키지 않는 데 중요하다.

### 3.3 context switching 비용이 줄어든다

`Runtime Context Rule` 덕분에 매번 전체 standard를 읽지 않아도 된다.

일상 작업에서는 원칙적으로 다음만 읽으면 된다.

- `AGENTS.md`
- `workflow/STATUS.md`
- 현재 작업에 필요한 active spec / ADR / task
- 필요한 경우에만 skill / workflow file

이 구조는 token 절약과 latency 감소에 직접적으로 도움이 된다.

### 3.4 기존 문서 자산을 버리지 않고 재배치한다

기존 문서가 사라지는 것이 아니다. 역할이 더 명확한 위치로 이동한다.

| 기존 artifact / 습관 | 새 위치 | 판단 |
|---|---|---|
| `project_map` | `arch/current-architecture.md` | 유지. 구조와 주요 flow snapshot으로 흡수 |
| `history.md` | `reports/progress.md` | 유지. milestone/change history로 흡수 |
| `AIHistory` | `reports/progress.md`, `reports/qna-log.md`, task file, archive | 선별 유지 |
| provider-specific instruction | `AGENTS.md`를 가리키는 thin adapter | 유지하되 중복 제거 |
| token-saving DevTool | project-local skill / adapter | 유지하되 contract만 표준화 |
| prompt file | `tasks/`, `workflow/NEXT.md`, `reports/progress.md` | 재사용 가치가 있으면 유지 |
| 임시 reasoning note | ADR candidate, qna-log, open-questions | 유용한 것만 유지 |

### 3.5 다른 사람과 공유하기 쉬워진다

개인적인 용어보다 다음과 같은 표준 용어를 쓰면 공유성이 좋아진다.

- ADR
- quality bar
- traceability
- role
- I/O contract
- skill
- workflow
- checkpoint
- runtime context

이것은 나중에 프로젝트를 공개하거나, 회사 업무에 일부 적용하거나, 다른 사람에게 설명할 때 유리하다.

## 4. 나빠질 수 있는 점

### 4.1 작은 작업도 오래 걸릴 수 있다

가장 큰 위험은 harness가 모든 작은 작업을 다음 순서로 강제하는 것이다.

```text
spec → ADR → final architecture → test plan → task → eval
```

이렇게 되면 간단한 UX polish나 작은 bug fix도 며칠짜리 문서 작업이 된다.

그래서 v2.7에서는 `Fast MVP exception`이 필요하다.

핵심은 다음이다.

```text
낮은 blast-radius 개인 MVP는 먼저 working version을 만든다.
위험 구간에 들어가기 전에 architecture/test gate를 강화한다.
```

### 4.2 token과 latency가 증가할 수 있다

agent가 매번 전체 harness 문서를 읽으면 token이 늘고 응답도 느려진다.

그래서 full standard는 bootstrap/reference 용도로만 사용해야 한다. 평소에는 runtime artifact만 읽어야 한다.

즉, harness 문서는 다음 상황에서만 읽는다.

- 새 프로젝트 초기화
- 기존 프로젝트 retrofit
- harness upgrade
- 명시적 audit

### 4.3 Q&A log가 쓰레기장이 될 수 있다

모든 대화를 `reports/qna-log.md`에 넣으면 나중에 아무도 읽지 않는 파일이 된다.

기록 대상은 다음 정도로 제한해야 한다.

- 프로젝트 구조 이해에 도움이 되는 Q&A
- 나중에 같은 결정을 반복하지 않게 해주는 rationale
- reusable concept
- 실패 원인과 해결 방향
- ADR 후보로 이어질 수 있는 질문

기록하지 말아야 할 것은 다음이다.

- 단순 command syntax
- 일회성 debugging 잡담
- 일반 AI 질문
- 프로젝트와 무관한 학습 질문
- 이미 `AGENTS.md`나 `STATUS.md`에 있는 내용의 중복

### 4.4 DevTool 통합이 새 프로젝트가 될 수 있다

통합 `ysdadev orchestrator`는 매력적이지만, 지금 당장 만들면 또 하나의 장기 프로젝트가 된다.

문제는 명확하다.

- 프로젝트별 stack이 다르다.
- Windows / WSL / Android / web / Python / Electron이 섞여 있다.
- 통합 CLI 자체를 유지보수해야 한다.
- 실제 본 프로젝트보다 도구 개발 시간이 커질 수 있다.
- AI provider의 agent, skill, MCP 기능이 계속 발전하고 있어서 직접 만든 통합 orchestrator의 수명이 짧을 수 있다.

따라서 지금은 통합 DevTool을 만들지 않는 것이 맞다.

현실적인 원칙은 다음이다.

```text
Harness = 문서 / 결정 / 상태 / 품질 / 작업 흔적의 표준
DevTool = 프로젝트별 skill / adapter
AI provider = agent / skill / MCP / project instruction 실행 표면
Portfolio orchestrator = 반복된 불편이 충분히 검증된 뒤에만 검토
```

### 4.5 기존 프로젝트 adoption이 죄책감 audit가 될 수 있다

기존 프로젝트를 들여다보면 항상 문제가 나온다.

- 오래된 구조
- 불완전한 테스트
- 숨은 schema decision
- 문서 누락
- rollback 부재
- 임시 코드

하지만 이걸 전부 고치려고 하면 harness가 프로젝트를 멈추게 만든다.

그래서 existing project adoption의 핵심은 다음이어야 한다.

```text
visibility first, not refactoring
```

즉, 발견하되 전부 막지 않는다. active blocker와 checkpoint를 분리한다.

## 5. 기존 내용 중 이번 workflow에 계속 가져갈 것

### 5.1 project map의 장점

`project_map`은 버릴 대상이 아니다. 오히려 좋은 발명에 가까웠다.

다만 이름과 위치를 바꾼다.

```text
project_map → arch/current-architecture.md
```

여기에 들어갈 내용은 다음이다.

- one-line summary
- runtime flow
- sync/main flow
- key modules/directories
- data flow
- build/test/run commands
- external dependencies
- known assumptions
- known risks
- Mermaid diagram if useful

### 5.2 history.md의 장점

`history.md`는 프로젝트를 다시 잡을 때 중요하다. 다만 status와 섞이면 읽기 어려워진다.

정리 방향은 다음이다.

```text
현재 상태 → workflow/STATUS.md
진행 이력 → reports/progress.md
```

`STATUS.md`는 dashboard이고, `progress.md`는 log/history다.

### 5.3 AIHistory의 장점

AIHistory는 모든 내용을 보관하면 너무 무겁다. 하지만 다음은 가치가 있다.

- 중요한 prompt
- 실패한 접근과 이유
- 결정이 바뀐 이유
- agent/provider 변경 시 필요한 context
- 재현 가능한 작업 단위

따라서 AIHistory는 그대로 누적하기보다 선별해서 아래로 흡수한다.

- task file
- progress
- qna-log
- ADR candidate
- release note
- archive

### 5.4 token-saving DevTool의 장점

DevTool은 이미 skill에 가까운 역할을 했다.

다만 앞으로는 통합 도구를 새로 만들기보다 다음만 표준화하는 것이 낫다.

- `status`
- `check` / `preflight`
- `diff-summary`
- `commit` / `safe-commit`
- `push`
- `phase-start` / `phase-complete`

중요한 것은 구현 통합이 아니라 **command vocabulary와 safety semantics의 통일**이다.

## 6. 이번 수정판에 반영한 사항

### 6.1 Init Harness v2.7

반영 사항:

- `Fast MVP exception` 추가
- task rule에 “user-visible milestone은 크게 유지” 명시
- concept capture / qna-log noise control 강화
- DevTool contract를 “통합 orchestrator 금지 기본값”으로 정리
- provider-neutral / project-neutral 구조 유지

### 6.2 Existing Project Adoption v2.1

반영 사항:

- Init Harness v2.7 기준으로 reference sync
- baseline ADR 파일명을 `arch/adr-000-existing-architecture-baseline.md`로 통일
- 기존 개인 프로젝트의 Fast MVP alignment 추가
- knowledge capture / qna-log noise rule 강화
- adoption 중 unified DevTool / orchestrator를 만들지 말라고 명시

## 7. 최종 판단

이번 개정은 적용하는 것이 맞다.

이유는 명확하다.

- 기존 노하우를 버리는 것이 아니다.
- project map, history, AIHistory, DevTool, prompt trace의 장점을 보존한다.
- 다만 표준 artifact로 재배치해서 중복과 파편화를 줄인다.
- AI provider 변경 시 context switching 비용을 줄인다.
- ADR/checkpoint를 통해 “내가 모르고 넘어간 결정”을 남긴다.
- 작은 작업이 무거워지는 부작용은 Fast MVP exception과 Runtime Context Rule로 제어한다.
- DevTool 통합은 지금 하지 않음으로써 새 장기 프로젝트가 생기는 것을 막는다.

따라서 현재 방향은 다음 문장으로 요약할 수 있다.

```text
내가 이미 해오던 AI 개발 운영 노하우를 버리는 것이 아니라,
표준 용어와 낮은 실행 부담을 가진 YSDA Harness로 정리한다.
```

## 8. 당장 적용 전략

추천 순서는 다음이다.

1. `YSDA Project Init Harness Standard v2.7`을 신규 프로젝트 기준으로 사용한다.
2. `YSDA Existing Project Harness Adoption Standard v2.1`을 기존 프로젝트 retrofit 기준으로 사용한다.
3. InkNote 같은 큰 기존 프로젝트에는 `Standard + 필요한 부분만 Audit`으로 적용한다.
4. DevTool 통합은 하지 않는다.
5. 각 프로젝트의 `AGENTS.md`, `STATUS.md`, `quality-bar.md`, `manual-test-checklist.md`가 실제로 agent에게 먹히는지 먼저 검증한다.
6. 반복되는 불편이 충분히 쌓이면 그때 portfolio-level orchestrator를 다시 검토한다.

