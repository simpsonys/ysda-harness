# Task: YSDA Harness v2.8.9 — Standards, Façade Registry, and Live Log Streaming Upgrade

## 1. 목적
YSDA 하네스 표준을 v2.8.8에서 v2.8.9로 업그레이드하고, 공통 코어(Common), 기존 프로젝트 채택(Existing Adoption), 신규 프로젝트 초기화(Init) 표준의 갭을 메운다. 또한 façade 도구(`ysdadev.py`)에 실시간 로그 스트리밍(`log stream`) 기능 및 command capability registry 구조를 적용하고 검증한다.

## 2. 연결
- Spec: 별도 spec 없음 — 본 업그레이드는 ADR-010 주도이며 수용 기준은 ADR-010 "Verification Plan"이 보유 (§C17 경량 경로)
- ADR: [adr-010-v2.8.9-artifact-registry-streaming.md](../arch/adr-010-v2.8.9-artifact-registry-streaming.md) (Accepted)
- Test Case: `.\ysdadev.cmd check`, `python -m unittest discover -s tests`

## 3. 작업 내용
- [x] `arch/adr-010-v2.8.9-artifact-registry-streaming.md` 생성 및 의사결정 정의 (Accepted)
- [x] `workflow/STATUS.md` 업데이트 (Active Task 및 ADR 추가)
- [x] standards 문서 3개(`ysda-harness-common.md`, `ysda-existing-project-harness-adoption-standard.md`, `ysda-project-init-harness-standard.md`) v2.8.9 사양 업데이트 및 Changelog 반영
- [x] `scripts/ysdadev.py` 및 `.ysda-harness/devtool.json`에 `log stream` 명령어 및 capability registry 갱신
- [x] `ysdadev list --all`, `ysdadev list --json` 구현 및 검증
- [x] `AGENTS.md` 파일 mirror marker v2.8.9 동기화 및 런타임 규칙 동기화
- [x] `harness-version.json` 버전을 v2.8.9로 업그레이드
- [x] `.\ysdadev.cmd check` 실행 및 검증 통과
- [x] ADR-010 상태를 Accepted로 변경
- [x] 단위 테스트(`tests/test_ysdadev.py`)를 v2.8.9 contract(`canonical_name`, supported-only 기본 list, `--all`)에 맞춰 정정 및 통과
- [x] `ysdadev check`에 release/version 일관성 게이트(§C9 Freshness Pass) 추가
- [x] `workflow/STATUS.md`/`progress.md`/`qna-log.md`/`traceability-matrix.md`/`artifact-registry.md`/`harness-evolution-history.md` v2.8.9 closure 반영
- [x] `workflow/STATUS.md` 최종 완료 처리 및 Artifact Closure Gate 확인
- [ ] 로컬 Git 커밋 (`chore: close v2.8.9 governance/closure pass`) — owner 실행 예정
- [ ] 원격 Push — owner 명시적 승인 후에만

## 4. Definition of Done (DoD)
- [x] 모든 하네스 표준 문서 3개에 v2.8.9 변경 사항 반영 완료
- [x] `ysdadev`에 `log stream` 및 registry-backed list 기능 구현 및 정상 작동
- [x] `.\ysdadev.cmd check`에서 에러 0건 확인 (release 일관성 게이트 포함)
- [x] `python -m unittest discover -s tests` 전체 PASS (실패 테스트 0건, IO-CONTRACT 준수)
- [x] `AGENTS.md` 및 `harness-version.json`이 v2.8.9로 동기화 완료
- [x] `STATUS.md` 및 `progress.md`, `qna-log.md`, `traceability-matrix.md`, `artifact-registry.md`가 Artifact Closure Gate 조건에 맞춰 갱신 완료
- [ ] 로컬 Git 커밋 완료 (owner 실행, Push하지 않음)

## 5. Rollback
- `git checkout -- standards/` 및 `git checkout -- scripts/` 등을 수행하여 변경 전 상태로 복구
