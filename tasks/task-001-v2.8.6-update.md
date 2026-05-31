# 작업: YSDA 하네스 v2.8.6 업데이트 (Artifact Closure Gate 및 런타임 워크플로우 강화)

## 목적
에이전트의 반복적인 실수(임시 계획 파일 생성, 작업 상태 업데이트 누락 등)를 하네스 워크플로우 자체에서 방지하도록 표준을 v2.8.6으로 판올림.

## 연결
- ADR: v2.8.6 업데이트 방향

## 작업 내용
- [x] `standards/ysda-harness-common.md` 업데이트 (Artifact Closure Gate, 런타임 사이클, DevTool 확장)
- [x] `standards/ysda-project-init-harness-standard.md` 업데이트 (AGENTS.md 미러링 지침)
- [x] `standards/ysda-existing-project-harness-adoption-standard.md` 업데이트 (AGENTS.md 미러링 및 임시 계획 파일 금지)
- [x] `AGENTS.md` 업데이트 (Runtime Work Cycle 요약 삽입)
- [x] 기존 v2.8.5 참조 및 문서 구조 가이드 업데이트
- [x] `workflow/STATUS.md` 및 `reports/progress.md` 업데이트

## Definition of Done
- [x] 모든 표준 문서의 버전이 v2.8.6으로 변경됨
- [x] Artifact Closure Gate가 정의되고 AGENTS.md에 미러링됨
- [x] 임시 계획 파일(`implementation_plan.md` 등) 생성 금지 명시
- [x] DevTool에 `device`, `package` 관련 명령어가 추가됨
- [x] 로컬 `ysdadev` 명령어로 기본 검증 통과 (info, list, doctor)
- [x] 본 저장소 자체에 Artifact Closure Gate 적용 및 로컬 커밋 완료
