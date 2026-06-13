# Life → Work Harness Derivation

이 문서는 `ysda-work-harness`가 `ysda-life-harness`의 안정화된 구조에서 어떻게 파생되었는지 설명합니다.

## 재사용한 개념 (Reused from Life Harness Core)
- 저장소 레이아웃: `harness/{contracts,schemas,templates,prompts,workflows,scripts,config}` + `examples/` + `docs/` + `tests/` + 루트 메타데이터.
- **도메인 추상화**: 폴더명을 하드코딩하지 않고 `vault_config.local.yaml`의 도메인→경로 매핑으로 해석.
- **Harness Core vs Private Vault** 분리, `.gitignore`로 사적/기밀 데이터 격리.
- 입력 처리 파이프라인(사실/감정/해석 분리 → 라우팅 → Markdown 변환).
- Status/Log/Dashboard식 가시성, Traceability, 템플릿 기반 노트.
- Markdown/Obsidian-first, DB/웹앱/LLM Wiki 미도입.

## 바꾼 것 (Adapted for Work)
| 항목 | Life Harness | Work Harness |
| :--- | :--- | :--- |
| 도메인 | health/finance/family/… | projects/meetings/decisions/actions/risks/people/references/work_boundary |
| Daily 파일 | **금지** (Weekly 통합) | **유지** (`daily_work_log`은 업무 맥락 추적에 유용) |
| Source Bundle 아카이브 | 항상 원본 보존 | **기밀 인지형** — `restricted`는 verbatim 보존 금지, 공식 시스템은 링크 참조 |
| 민감도 | 개인 사적 정보 | `confidentiality` 5단계 필드 도입 (public_sample…restricted) |
| 우선순위 | 건강>수면>가족>… | 회사 산출만 최적화 ❌ — 집중·건강·수면·지속가능성·커리어 선택권 보호, **Work Boundary first-class** |
| 공식 시스템 | N/A | Jira/Confluence/메일/캘린더를 **대체하지 않음**, 링크로 보완 |

## 파생 절차 (How it was derived)
1. Life Harness의 `harness/` 골격을 복제.
2. `vault_config`의 `domains`를 업무 도메인으로 교체.
3. contracts/prompts에 **confidentiality-first** 규칙과 경계 보호 원칙 추가.
4. 10종 업무 템플릿 신규 작성, 스키마에 `confidentiality` 공통 필드 추가.
5. examples를 **가짜 업무 데이터**로 작성 (Life 개인 데이터·실제 회사 데이터 모두 미포함).

## 불변식 (유지되는 핵심)
개인/회사 데이터 비포함 · 도메인 추상화 · Traceability · Markdown-first · 과도한 기밀 저장 금지.
