# Roadmap

YSDA Life Harness Core의 방향성입니다. (사적 삶의 로드맵이 아니라 **harness 제품 로드맵**입니다.)

## Now (완료/진행)
- [x] Harness Core / Private Vault 분리 구조 도입.
- [x] 도메인→경로 매핑 config 개념 도입.
- [x] 가짜 데이터 예시(`examples/`) 및 수동 스모크 테스트.
- [x] Structure Sync 계약과 Startup Cockpit 샘플 도입.

## Next
- [ ] 사적 볼트를 별도 `YSDA-Life-Vault/` 디렉터리/repo로 물리적 이주 (현재는 git-ignore 격리).
- [ ] 템플릿/스키마 정합성 자동 점검(선택적, 가벼운 검증 노트 수준).
- [ ] 도메인 키 ↔ config 매핑 일관성 린트 체크리스트 강화.

## Later
- [ ] `ysda-work-harness` 파생 harness 부트스트랩 가이드 정식화 (README의 파생 섹션 확장).
- [ ] 다국어(영어) harness core 변형 옵션 검토.

## Non-goals (명시적 제외)
- 데이터베이스 도입 ❌
- 별도 애플리케이션 레이어 ❌
- LLM Wiki 통합 ❌
- Markdown/Obsidian-first 원칙 이탈 ❌
