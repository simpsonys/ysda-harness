# 작업: YSDA 하네스 v2.8.7 업데이트 (무결성 및 일관성 강화)

## 목적
v2.8.6에서 발견된 모드/깊이 설정의 모호함을 해소하고, `AGENTS.md` 버전 미러링 및 체크포인트 스윕 규칙을 도입하여 하네스 운영의 무결성을 강화.

## 연결
- ADR: v2.8.7 업데이트 방향 (Common/Init/Existing 표준 반영 완료)

## 작업 내용
- [x] `AGENTS.md` v2.8.7 판올림 및 Mirror Marker (`<!-- ysda-runtime-mirror ... -->`) 삽입
- [x] `harness-version.json` 메타데이터 구조 개선 (`adoption_depth`, `agents_md_mirror_version` 추가)
- [x] `STATUS.md` 마일스톤 및 최근 이벤트 v2.8.7 동기화
- [x] `devtool.json` 버전 업데이트
- [x] 진화 이력(`harness-evolution-history.md`) 및 구조 가이드(`repo-structure-guide-v2_8_7.md`) 갱신
- [x] 기존 ADR 및 업그레이드 프롬프트 내 버전 참조 갱신

## Definition of Done
- [x] 모든 관련 문서와 메타데이터의 버전이 v2.8.7로 통일됨
- [x] `AGENTS.md`에 유효한 버전 미러 마커가 포함됨
- [x] `harness-version.json`에 분리된 `adoption_depth` 필드가 반영됨
- [x] 로컬 검증 및 Artifact Closure Gate 통과

## Rollback
- Git checkout v2.8.6
