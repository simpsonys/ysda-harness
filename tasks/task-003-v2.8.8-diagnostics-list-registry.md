# 작업: YSDA 하네스 v2.8.8 업데이트 (diagnostics 및 registry-backed list)

## 목적
`ysdadev list` 누락 drift를 방지하고, 실패 조사 시 prompt-ready diagnostic bundle을 생성하는 표준/도구 흐름을 도입한다.

## 연결
- Spec: [Spec-001](../specs/spec-001-v2.8.8-diagnostics-list-registry.md)
- ADR: [ADR-009](../arch/adr-009-v2.8.8-diagnostics-list-registry.md)

## 작업 내용
- [x] Common/Init/Existing 표준 문서 v2.8.8 동기화
- [x] `AGENTS.md` 및 `.ysda-harness/harness-version.json` v2.8.8 미러 갱신
- [x] `ysdadev` execution registry 도입 및 `list`/`list --json` registry 렌더링
- [x] `diagnose`, `log collect`, `log summarize <bundle>` 구현
- [x] `.ysda-harness/devtool.json`, `.ysda-harness/devtool.md` 명령 계약 갱신
- [x] registry/list/devtool drift 및 diagnostics/redaction 테스트 추가
- [x] STATUS, progress, evolution history, traceability, artifact registry 갱신

## Definition of Done
- [x] `.\ysdadev.cmd list` PASS
- [x] `.\ysdadev.cmd list --json` PASS
- [x] `.\ysdadev.cmd doctor` PASS
- [x] `.\ysdadev.cmd diagnose` PASS
- [x] Python test suite PASS
- [x] Artifact Closure Gate 문서 갱신 완료
- [x] 원격 push 미수행

## Rollback
- Git checkout 직전 커밋으로 v2.8.7 상태 복원.
