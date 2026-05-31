# Existing Project Harness Adoption Standard — v1.0 → v1.1 Delta

> 기존 `existing_project_harness_adoption_standard_v1_0.md`에 붙여넣어 v1.1로 올리는 변경분.
> 목적: (1) Init Harness v2.5와 동기화, (2) "숨은 결정 발굴" + "checkpoint 메커니즘" 보강.
> 신규 섹션은 §21~§25로 append. 기존 번호는 유지.

---

## A. 신규 섹션 (§20 뒤에 삽입)

### 21. Hidden decision discovery checklist

Adoption의 핵심 목표는 "생각하지 못했던 결정/문제"를 드러내는 것이다.
그러려면 agent는 다음 렌즈를 **순서대로** 훑어 implicit decision을 찾는다. (코드는 수정하지 않는다. 발견만 한다.)

| # | 렌즈 | 찾을 것 | 자주 숨는 곳 |
|---|---|---|---|
| 1 | Storage / schema | 저장 포맷, 스키마, 버전 관리 유무 | JSON shape, 파일 vs DB, migration 부재 |
| 2 | Sync / merge / conflict | 다중 기기·클라우드 동기화 충돌 처리 | last-write-wins 암묵 가정, merge 전략 없음 |
| 3 | Encoding / line ending | 문자 인코딩, 개행 | CP949 vs UTF-8, CRLF vs LF |
| 4 | Error / failure mode | 실패 시 동작 | silent fail, 부분 write, retry 없음 |
| 5 | Concurrency / session | 동시 실행, 다중 agent/session | 락 없음, 상태 경합 |
| 6 | Auth / secrets | 인증·키 위치 | repo에 평문 key, env 의존 미문서화 |
| 7 | Data lifecycle | create/update/delete/export/archive/recover | 삭제 후 복구 경로 없음 |
| 8 | External dependency 가정 | API quota, breaking change, offline | 외부 서비스 가용성 암묵 가정 |
| 9 | Build/deploy 재현성 | 환경 의존, 숨은 로컬 상태 | localhost와 배포 환경 동작 차이 |
| 10 | Privacy boundary | 실데이터/원문이 repo·log에 노출 | 민감 데이터 commit, 로그 평문 |
| 11 | Rollback / migration | 되돌리기 경로 | 비가역 변경, migration 미정의 |

규칙:

- 각 렌즈에서 implicit decision이 발견되면 → `workflow/adr-candidates.md`(결정 필요) 또는 `quality/technical-debt-register.md`(품질 문제)에 기록한다.
- **기본 blocking = No.** §8의 active blocker(데이터 손실·secret 노출·빌드/테스트 불가·비가역 변경)에 해당할 때만 blocking.
- 한 adoption run에서 ADR candidate는 §9 규칙대로 **최대 5개.** 더 많이 나오면 나머지는 `adr-candidates.md` 하단 backlog에 제목만 적고 확장하지 않는다.

> 이 체크리스트가 "뻔한 것만 잡고 끝나는" audit을 막는다.

---

### 22. Checkpoint mechanism

"나중에 본다"를 명확한 큐로 만든다. 미루는 것이 방치가 되지 않게.

정의:

- **Checkpoint** = 지금 막지 않고, 정해진 trigger에 다시 보는 deferred 결정/부채.
- 저장 위치는 그대로 `workflow/adr-candidates.md`(결정)와 `quality/technical-debt-register.md`(부채)를 쓴다. 새 파일을 만들지 않는다.
- 단, `workflow/STATUS.md`에 **단일 한눈 큐**를 둔다.

STATUS.md에 추가하는 블록:

```markdown
## Checkpoints (나중에 검토)

- `ADR-CAND-002` (Medium): <한 줄 요약> → 트리거: 다음 milestone
- `DEBT-003` (Low): <한 줄 요약> → 트리거: 해당 영역 수정 시
```

Review trigger (시간 기반 nagging 아님):

- 다음 milestone 시작 시
- release 직전
- 해당 영역 코드를 건드릴 때
- owner가 직접 호출할 때

규칙:

- checkpoint는 현재 milestone을 막지 않는다. active blocker(§8)로 올라설 때만 gate가 된다.
- checkpoint를 처리하기로 하면 → §9 promotion(§25)으로 ADR 승격 또는 task로 분해.

---

### 23. Concept capture during adoption (Init Harness §22 정렬)

Adoption 중 owner가 legacy에 대해 질문하면("이거 왜 이래?", "이 패턴 뭐야?") agent는 답변만 하지 않는다.

- 한국어로 답하고, 동시에 `doc/{title}.md`로 저장한다 (구체적 제목, 1주제 1파일).
- `workflow/artifact-registry.md`에 등록한다.
- 특히 §21에서 발견한 hidden decision을 설명할 때, 그 설명을 반드시 doc로 남긴다.

예외: 프로젝트 무관 일반 질문, 단순 command/syntax → repo에 안 남기고 별도 AI 창에서 처리.

> Audit은 "왜 이렇게 돼 있나" 질문이 가장 많이 나오는 단계 = 학습 자산이 가장 많이 나오는 단계.

---

### 24. Q&A / audit logging (Init Harness §24 정렬)

```text
reports/qna-log.md   # append-only
```

- 프로젝트 관련 질의응답·판단 근거를 최대한 기록한다. Audit 단계 Q&A는 특히 가치 높음.
- 승격: 재사용 개념 → `doc/{title}.md`(§23), 구조 결정 → ADR(§25), 품질 문제 → debt-register.
- 제외: 단순 command/syntax, 프로젝트 무관 질문 (별도 AI 창).
- 형식: `날짜 / Q 요약 / A·결론 요약 / 연결 문서`. 한 줄~수 줄. `STATUS.md` 오염 금지.

---

### 25. ADR candidate → ADR promotion & ID rule (Init Harness §25 정렬)

- `ADR-CAND-xxx`는 제안이지 확정 번호가 아니다. baseline은 `ADR-000` 고정.
- candidate를 owner가 승인하면 실제 ADR로 승격:
  1. `arch/` 스캔해 기존 최대 adr 번호 + 1을 할당 (`adr-{nnn}`).
  2. `Status: Proposed` → owner 승인 → `Accepted`.
  3. 승격된 ADR은 Init Harness v2.5 §9.2 포맷 사용: **Decision drivers + 대안×driver 비교 매트릭스** (lite Pros/Cons 표 대신).
  4. `adr-candidates.md`의 해당 항목에 승격된 `adr-{nnn}` 링크를 남긴다.
- 번호 재사용·재번호 금지. candidate ID와 ADR ID는 별도 namespace.

---

## B. 기존 섹션 수정

| 위치 | 현재 | 수정 |
|---|---|---|
| §16, §17, §19 | `project-init-harness-standard-v2_4.md` / `v2.4` 참조 | `...v2_5.md` / `v2.5` |
| §5 Standard 산출물 | (qna-log 없음) | `reports/qna-log.md` 추가 |
| §6 folder 표 | `doc/`: project context, glossary, concept notes | 뒤에 `(질문 → doc/{title}.md 자동 생성, §23)` 한 줄 |
| §9 candidate 템플릿 | Pros/Cons 표 | 하단에 한 줄: `승격 시 §25 → Init Harness v2.5 §9.2 driver 매트릭스 포맷 채택` |
| §12 quality bar | 카테고리만 | 하단에 한 줄: `측정 기준 예시는 Init Harness v2.5 §12.1 참고표 (non-blocking)` |
| §14 documentation map | (checkpoint 항목 없음) | `- [Checkpoints](workflow/STATUS.md#checkpoints-나중에-검토)` 추가 |

---

## C. 기존 project_map 정리 (참고)

개별 작성하던 `project_map`은 다음으로 분해되어 흡수된다. 별도 유지 불필요.

| project_map의 내용 | 새 위치 |
|---|---|
| 구조 / 모듈 / sync flow / 주요 흐름 | `arch/current-architecture.md` (§11, runtime·data flow + Mermaid) |
| 변경 history | `reports/progress.md` |
| 현재 상태 / 다음 액션 | `workflow/STATUS.md` |

"한눈 맵"이 필요하면 `arch/current-architecture.md`가 그 역할.

---

## D. Changelog (문서 상단 버전 표기 갱신)

```text
# Existing Project Harness Adoption Standard v1.1

## v1.1 changes
- add §21 Hidden decision discovery checklist (숨은 결정 발굴 렌즈)
- add §22 Checkpoint mechanism (deferred 단일 큐 + review trigger)
- add §23 Concept capture (Init §22 정렬)
- add §24 Q&A/audit logging (Init §24 정렬)
- add §25 ADR candidate→ADR promotion & ID rule (Init §25 정렬)
- sync version refs v2.4 → v2.5; ADR 승격 시 driver 매트릭스 포맷
- project_map → current-architecture/progress/STATUS 분해 명시
```
