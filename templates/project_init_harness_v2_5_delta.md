# Project Init Harness Standard — v2.4 → v2.5 Delta

> 이 문서는 기존 `project_init_harness_standard_v2_4.md`에 붙여넣어 v2.5로 올리기 위한 변경분이다.
> 기존 섹션 번호는 그대로 두고, 신규 규칙은 §22~§26으로 **append** 한다. (RFC식 유지 — 전체 renumber로 인한 cross-ref 깨짐 방지.)
> 신규 섹션은 관련 기존 섹션에 한 줄 forward-reference만 추가한다.

---

## A. 신규 섹션 (문서 끝, Appendix A 앞에 삽입)

### 22. Concept capture rule

Owner가 프로젝트 진행 중 개념/기술/용어/패턴에 대해 질문하거나 설명을 요구하면, agent는 답변만 하고 끝내지 않는다. 반드시 문서로 남긴다.

Trigger:

- owner가 "~가 뭐야 / 설명해줘 / 왜 이렇게 해 / 차이가 뭐야" 류의 개념·기술 질문을 할 때.

Action:

1. 한국어로 답한다.
2. 동시에 `doc/{title}.md`로 저장한다. 구체적 제목, 1주제 1파일. 포괄적 제목으로 한 파일에 몰지 않는다.
3. `workflow/artifact-registry.md`에 등록한다.

`doc/{title}.md` 형식 (간결하게, 장황 금지):

```markdown
# {개념/기술 제목}

## 핵심
<2~4줄 정의>

## 이 프로젝트와의 관련성
<왜 지금 중요한가, 어디에 쓰이나>

## 선택지 / trade-off (있으면)
<표 또는 짧은 목록>

## 참고
<링크, 관련 ADR/spec>
```

예외 (§24와 연동): 프로젝트와 무관한 일반 질문, 아주 단순한 command/syntax 질문은 `doc/`로 만들지 않는다. 별도 AI 창에서 처리한다.

> 목적: "AI가 끝내고 나는 모름" 상태를 막는다. 질문이 곧 재사용 가능한 학습 자산이 되게 한다.

---

### 23. Task rule

Task는 spec/ADR과 동일하게 파일로 명세한다.

파일:

```text
tasks/task-{nnn}-{specific-title}.md
```

원칙:

- 한 task = 하나의 검토·커밋·rollback 가능한 단위. 작게 분할한다.
- 포괄적 task("전부 구현") 금지. 구체적 단위로 쪼갠다.

필수 필드:

```markdown
# task-{nnn}: {title}

## 목적
<1~2줄>

## 연결
- spec: spec-{nnn}
- ADR: ADR-{nnn} (Accepted)
- Test: TC-{nnn} / qa/test-plan-{nnn}

## 작업 내용
<체크 가능한 단위>

## Definition of Done
- [ ] <완료 판정 기준>

## Rollback
<되돌리는 방법 / 영향 범위>
```

분할 granularity와 owner checkpoint granularity를 **분리**한다:

| 축 | 기준 | 빈도 |
|---|---|---|
| Task 분할 | 추적·이해·복구 단위 | 잘게 |
| Owner stop (checkpoint) | risk gate에서만 | 드물게 |

Owner stop은 다음에서만 발생한다:

- 데이터 손실 위험, schema 변경/migration
- 외부 auth, 배포, 실(real)-user-data write/apply
- ADR 미승인 결정 필요
- 2회 연속 동일 실패

그 외에는 task 완료 후 자동 진행하고 `workflow/STATUS.md`만 갱신한다. Tiny user-facing checkpoint를 남발하지 않는다.

---

### 24. Q&A logging rule

프로젝트 관련 질의응답과 결정 근거는 최대한 로깅한다.

파일:

```text
reports/qna-log.md   # append-only
```

기록 대상:

- 아키텍처/설계 논의와 그 판단 근거
- 명확화(clarification) 질문과 결론
- 시도 → 실패 → 원인 → 대응

승격(promotion):

- 재사용 가능한 개념 → `doc/{title}.md` (§22)
- 구조 결정 → `arch/adr-*` (§9)
- qna-log에는 "결론 + 승격된 문서 링크"만 남겨도 된다.

제외 (repo에 남기지 않고 별도 AI 창에서 처리):

- 아주 단순한 command/syntax 질문 (예: 빌드 명령, git 사용법)
- 프로젝트와 무관한 일반 질문/잡담

형식 (한 줄~수 줄, 장황 금지):

```markdown
## YYYY-MM-DD
- Q: <질문 요약>
  A: <결론/답변 요약>
  → doc/{title}.md | ADR-{nnn} (있으면)
```

`workflow/STATUS.md`는 오염시키지 않는다. 로그는 `reports/`에만 둔다 (§18 low-noise 규칙 유지).

---

### 25. ID allocation rule

모든 번호 산출물(`spec`, `adr`, `task`, `QS`, `TC`, `eval`)은 다음을 따른다:

- 신규 생성 전 해당 디렉토리를 스캔해 **기존 최대 번호 + 1**을 할당한다.
- 번호 재사용 금지. 삭제 후 빈자리 메우기 금지. 재번호(renumber) 금지.
- 충돌이 의심되면 멈추고 owner에게 보고한다.

> 목적: PC/모바일/다중 agent·다중 session 환경에서 번호 충돌과 추적 단절을 방지한다.

---

### 26. Trivial / non-trivial 판정 규칙

여러 gate(§11 final architecture, §14 test gate, §16 readiness gate)가 "non-trivial"을 전제하므로 기준을 고정한다.

다음 중 **하나라도** 해당하면 non-trivial로 보고 해당 gate를 적용한다:

- (a) persistence / schema 변경
- (b) 외부 IO · 네트워크 · API · webhook · 파일/메시지 수신
- (c) security / privacy / credential 관련
- (d) 데이터 migration · 삭제
- (e) 2개 이상 모듈/파일에 걸친 변경
- (f) 되돌리기 어려운 작업

모두 아니면 trivial로 보고 경량 처리한다(별도 ADR/final architecture 없이 task만으로 진행 가능).

---

## B. 기존 섹션 수정

### B-1. §9.2 ADR format — 비교 매트릭스 필수화 (④)

기존 `## Decision brief` 블록 **다음에** 아래 두 블록을 필수로 추가한다.

```markdown
## Decision drivers
- 이 결정이 만족시키려는 quality bar / 제약 (quality/quality-bar.md 항목 참조)

## 대안 비교
| 대안 | <driver-1> | <driver-2> | 복잡도 | 리스크 | 비고 |
|---|---|---|---|---|---|
| A (추천) | … | … | … | … | … |
| B | … | … | … | … | … |
| C | … | … | … | … | … |
```

규칙: ADR은 "A가 나아 보임" 식 서술로 끝내지 않는다. driver 기준 표 비교로 결정한다. (대안 수는 §9.3 유지: 2~3개.)

### B-2. §12 Quality Bar — measurable 참고표 추가 (⑤, non-blocking)

§12 끝에 아래를 추가한다.

```markdown
### 12.1 측정 기준 참고표 (non-blocking reference)

아래는 각 카테고리를 측정 가능하게 만들 때의 합리적 기본값 예시다.
강제(blocking)가 아니다. architecturally significant한 bar(= ADR을 driving하는 bar)에만 선택적으로 붙이면 된다.

| Category | 측정 예시 |
|---|---|
| Data Safety | write 실패/중단 시 원본 무손실. 모든 파괴적 연산에 복구 경로(backup/undo/trash) 존재 |
| Privacy | 민감 원문(개인정보/금융/credential)이 repo·log·외부 전송에 평문으로 남지 않음 |
| Testability | 외부 도구/네트워크 없이 핵심 로직 테스트 가능. 핵심 경로 TC 존재 |
| Observability | 실패 시 원인 식별 가능한 로그/상태 출력. 에러가 silent하지 않음 |
| Recoverability | 삭제/오류/migration 후 직전 상태로 복귀 가능. rollback 절차 문서화 |
| Simplicity | MVP 핵심 경로에 불필요한 추상화/의존성 없음. 신규 의존성은 근거 필요 |
| Maintainability | 다음 session이 STATUS + 해당 spec/ADR만 읽고 작업 재개 가능 |
| Performance (해당 시) | 주요 작업 체감 지연 기준선 설정 (예: 로컬 명령 응답 < N초) |

기준이 떠오르지 않으면 위 기본값을 그대로 쓰고, 프로젝트 특성에 맞게 숫자만 조정한다.
```

### B-3. §3.1 Minimum bootstrap artifacts — 산출물 추가

bootstrap 산출물 목록에 추가:

```text
reports/qna-log.md
```

그리고 §3.1 하단에 한 줄 추가:

```text
bootstrap 시 §8/§9/§22/§23 규칙을 .agents/skills/ 아래 thin skill로 생성한다
(예: spec-writer.md, adr-writer.md, concept-capture.md, task-writer.md).
skill 파일은 규칙 전문을 복붙하지 말고 해당 섹션을 가리킨다.
```

### B-4. Forward-reference 한 줄씩 추가

- §8(Spec rule) 끝: `> Task 분할은 §23, 개념 문서화는 §22 참조.`
- §0.2 끝: `> doc/{title}.md 자동 생성 trigger는 §22 참조.`
- §18(Low-noise) 끝: `> Q&A 로깅은 §24 참조 (STATUS 아닌 reports/에만).`

---

## C. 버그 / 일관성 수정

| 위치 | 현재 | 수정 |
|---|---|---|
| §15 하위 절 | `### 14.1`, `### 14.2` | `### 15.1`, `### 15.2` |
| §21 하위 절 | `### 20.1` ~ `### 20.4` | `### 21.1` ~ `### 21.4` |
| §20 retrofit 산출물 | `docs/current-state.md` | `doc/current-state.md` (§0.2 default와 일치) |
| Appendix A 프롬프트(2번 항목) | `docs/project/*` 언급 | `doc/` 기준으로 문구 정리 (docs/는 hosted site일 때만) |

---

## D. Changelog (문서 상단 버전 표기 갱신)

```text
# Project Init Harness Standard v2.5

## v2.5 changes
- add §22 Concept capture rule (질문 → doc/{title}.md 강제)
- add §23 Task rule (작은 단위 분할 + 분할/checkpoint granularity 분리)
- add §24 Q&A logging rule (reports/qna-log.md, 최대 로깅 / trivial·off-project 제외)
- add §25 ID allocation rule (번호 충돌 방지)
- add §26 trivial/non-trivial 판정 기준
- modify §9.2 ADR: Decision drivers + 대안 비교 매트릭스 필수
- modify §12: 측정 기준 참고표(non-blocking) 추가
- fix §15/§21 하위 절 번호, §20 docs→doc 모순
```
