# Changelog

Work Harness Core(공유 가능한 운영 레이어)의 변경 이력. 사적 업무 볼트 데이터는 추적하지 않습니다.

## [Unreleased]

### Added
- `ysda-life-harness`에서 파생된 Work Harness Core 초기 구조.
- `harness/config/vault_config.example.yaml` — 업무 도메인→경로 매핑 + confidentiality 기본값.
- `harness/contracts/inbox_io_contract.md` — 기밀 우선(confidentiality-first) 라우팅 계약.
- `harness/prompts/process_work_inbox.md` — 12-step 처리 파이프라인.
- `harness/schemas/note_frontmatter.schema.md` — 10종 노트 + 공통 `confidentiality` 필드.
- `harness/templates/` — daily_work_log / weekly_work_review / project_note / meeting_note / decision_record / action_item / risk_note / stakeholder_note / reference_note / work_boundary_note.
- `harness/workflows/` — inbox_processing, operations(daily/weekly/meeting/project/decision/risk/boundary/sanitize).
- `examples/` — 가짜 업무 데이터(`public_sample`): sample_inbox / sample_vault / sample_outputs.
- `docs/` — life-to-work-harness-derivation, confidentiality-policy, domain-model, workflow-overview, harness-core-checklist.
- `tests/harness_smoke_test.md`, 루트 `CHANGELOG/ROADMAP/STATUS`, `.gitignore`.

### Improvements over initial spec
- **Confidentiality 안전망**: `.gitignore`가 `*.sensitive.md`/`*.restricted.md`/`exports/`/`transcripts/`/`recordings/`도 차단.
- **공식 시스템 비대체 원칙** 명문화 (원문 복제 대신 링크/이슈키).
- **restricted verbatim 보존 금지**, 사람 정보 기본 `sensitive` + 별칭화.
- **Work Boundary 일급화 + 에스컬레이션** 흐름, Daily 유지(Life와의 의도적 차이) 문서화.
- **Sanitized Sample Generation** 워크플로우 추가.
