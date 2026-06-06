# YSDA 하네스 산출물 관리 대장 (Artifact Registry)

본 대장은 저장소 내부에서 현재 관리 및 활용 중인 **거버넌스·워크플로우·추적 산출물**(런타임 규칙, 워크플로우 문서, 품질 기준, 리포트, Spec/ADR/Task)의 상태와 목적을 추적합니다. `standards/`·`doc/`·`prompts/`·`scripts/`·`tests/`는 본 대장이 아니라 구조 가이드(`doc/harness-repository-structure-guide.md`)가 안내합니다.

## 활성 산출물 대장 (Active Artifact Registry)

| 파일 경로 | 산출물 유형 | 담당 역할 | 상태 (Status) | 상세 설명 |
|---|---|---|---|---|
| [AGENTS.md](../AGENTS.md) | 런타임 규칙 | 소유자 | Active | AI 에이전트의 개발 동작 규칙 (영어 고정) |
| [workflow/STATUS.md](STATUS.md) | 프로젝트 현황판 | 기획자 | Active | 소유자 전용 실시간 프로젝트 대시보드 (한국어) |
| [workflow/ROLES.md](ROLES.md) | 표준 정의서 | 기획자 | Active | 프로젝트 역할 권한 및 한계 정의 |
| [workflow/IO-CONTRACT.md](IO-CONTRACT.md) | 표준 정의서 | 기획자 | Active | 단계별 산출물 입출력 계약 및 핸드오프 체크리스트 |
| [workflow/artifact-registry.md](artifact-registry.md) | 추적 관리 대장 | 기획자 | Active | 본 산출물 통합 관리 대장 문서 |
| [workflow/traceability-matrix.md](traceability-matrix.md) | 관계 매트릭스 | 기획자 | Active | 비즈니스 요구사항과 설계 결정, 테스트 간의 연결성 매핑 |
| [quality/quality-bar.md](../quality/quality-bar.md) | 최소 품질 기준 | 검증자/QA | Active | 저장소 품질을 결정하는 5대 정량적 기준 수립 |
| [reports/progress.md](../reports/progress.md) | 진척 로그 저널 | 기획자 | Active | 프로젝트 개발 히스토리 및 스프린트 마일스톤 로그 |
| [reports/qna-log.md](../reports/qna-log.md) | 질의응답 저널 | 기획자 | Active | 주요 설계 의문 사항 및 소유자 결정 답변 영구 아카이빙 |
| [specs/spec-001-v2.8.8-diagnostics-list-registry.md](../specs/spec-001-v2.8.8-diagnostics-list-registry.md) | 기능 명세서 | 기획자 | Active | v2.8.8 diagnostics 및 registry-backed list 수용 기준 |
| [arch/adr-001-common-core-and-mode-adapters.md](../arch/adr-001-common-core-and-mode-adapters.md) | ADR 결정서 | 설계자 | Accepted | Common Core와 Mode 어댑터 분리 설계 승인안 |
| [arch/adr-002-project-local-ysdadev-facade.md](../arch/adr-002-project-local-ysdadev-facade.md) | ADR 결정서 | 설계자 | Accepted | 프로젝트 로컬 `ysdadev` Façade 도입 승인안 |
| [arch/adr-003-two-file-snapshot-no-default-flat-bundle.md](../arch/adr-003-two-file-snapshot-no-default-flat-bundle.md) | ADR 결정서 | 설계자 | Accepted | 2파일 하네스 로컬 스냅샷 규격 승인안 |
| [arch/adr-004-ci-artifact-retention-and-rolling-release.md](../arch/adr-004-ci-artifact-retention-and-rolling-release.md) | ADR 결정서 | 설계자 | Accepted | CI/CD 빌드 산출물 보존 및 롤링 배포 채널 설계 승인안 |
| [arch/adr-005-git-history-over-versioned-file-hoarding.md](../arch/adr-005-git-history-over-versioned-file-hoarding.md) | ADR 결정서 | 설계자 | Accepted | 템플릿 버전 백업 제거 및 Git 이력 대체 원칙 승인안 |
| [arch/adr-006-self-apply-harness-to-canonical-repo.md](../arch/adr-006-self-apply-harness-to-canonical-repo.md) | ADR 결정서 | 설계자 | Accepted | 본 표준 저장소 자체에 대하 하네스 자체 적용 가이드 승인안 |
| [arch/adr-007-v2.8.6-runtime-closure-workflow.md](../arch/adr-007-v2.8.6-runtime-closure-workflow.md) | ADR 결정서 | 설계자 | Accepted | 런타임 종료 절차 및 Artifact Closure Gate 승인안 |
| [arch/adr-008-v2.8.7-integrity-consistency-pass.md](../arch/adr-008-v2.8.7-integrity-consistency-pass.md) | ADR 결정서 | 설계자 | Accepted | 하네스 운영 무결성 및 일관성 강화 승인안 |
| [arch/adr-009-v2.8.8-diagnostics-list-registry.md](../arch/adr-009-v2.8.8-diagnostics-list-registry.md) | ADR 결정서 | 설계자 | Accepted | ysdadev diagnostics 및 registry-backed list 도입 승인안 |
| [arch/adr-010-v2.8.9-artifact-registry-streaming.md](../arch/adr-010-v2.8.9-artifact-registry-streaming.md) | ADR 결정서 | 설계자 | Accepted | Artifact Lifecycle Matrix, capability registry, log stream 도입 승인안 (v2.8.9) |
| [tasks/task-001-v2.8.6-update.md](../tasks/task-001-v2.8.6-update.md) | 작업 기록 | 실행자 | Done | v2.8.6 Artifact Closure Gate/런타임 워크플로우 작업 |
| [tasks/task-002-v2.8.7-update.md](../tasks/task-002-v2.8.7-update.md) | 작업 기록 | 실행자 | Done | v2.8.7 무결성/일관성 강화 작업 |
| [tasks/task-003-v2.8.8-diagnostics-list-registry.md](../tasks/task-003-v2.8.8-diagnostics-list-registry.md) | 작업 기록 | 실행자 | Done | v2.8.8 표준/도구/검증 동기화 작업 |
| [tasks/task-004-v2.8.9-standards-and-facade-update.md](../tasks/task-004-v2.8.9-standards-and-facade-update.md) | 작업 기록 | 실행자 | Done | v2.8.9 표준/façade/closure 정합화 작업 |
