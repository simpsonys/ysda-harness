# Changelog

본 저장소는 **Harness Core**(공유 가능한 운영 레이어)의 변경 이력을 기록합니다. 사적 볼트 데이터의 변경은 추적하지 않습니다.

## [Unreleased]

### Added
- `harness/` 코어 레이아웃: `contracts/`, `schemas/`, `templates/`, `prompts/`, `workflows/`, `scripts/`, `config/`.
- `harness/config/vault_config.example.yaml` — 도메인→경로 매핑 샘플 (하드코딩 폴더명 제거).
- `harness/schemas/` — `manifest.schema.md`, `note_frontmatter.schema.md`.
- `harness/workflows/inbox_processing.md` — 인박스 처리 워크플로우 정의.
- `examples/` — `sample_vault`, `sample_inbox`, `sample_outputs` (전부 가짜 데이터).
- `tests/harness_smoke_test.md` — 수동 시나리오 검증 절차.
- `docs/migration-private-vault-separation.md`, `docs/harness-core-checklist.md`.
- 루트 메타데이터: `CHANGELOG.md`, `ROADMAP.md`, `STATUS.md`.

### Changed
- `README.md`, `AGENTS.md` — Harness Core / Private Vault 분리 모델 반영, 절대 경로 및 사적 예시 제거, 도메인 추상화 규칙 추가.
- `contracts`/`prompts` 정제본을 `harness/` 아래 캐논으로 이전 (도메인 키 추상화, inknote frontmatter 제거).
- `.gitignore` — 사적 볼트 데이터 및 로컬 런타임 파일 제외 정책으로 갱신.

### Notes
- 사적 데이터는 **삭제하지 않고** git-ignore로 격리 (Obsidian 워크플로우 무중단).
- 정식 분리(별도 `YSDA-Life-Vault/` repo)는 ROADMAP의 후속 단계로 둠.
