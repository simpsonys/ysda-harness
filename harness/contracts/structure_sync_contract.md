---
type: harness_contract
name: structure_sync_contract
status: stable
---

# Structure Sync Contract

이 문서는 YSDA Life Harness의 폴더, 도메인, Source Bundle, 템플릿, 라우팅 규칙이 변경될 때 관련 문서가 함께 갱신되도록 강제하는 구조 동기화 계약입니다.

Harness Core는 공유 가능한 규칙 레이어이고, 실제 개인 기록은 Private Vault에 남아야 합니다. 따라서 구조 변경은 **core 문서/계약/예시**를 갱신하되 실제 개인 데이터는 절대 가져오지 않습니다.

---

## 1. 목적

구조 변경은 단일 파일 수정으로 끝나지 않습니다. 폴더나 운영 규칙이 바뀌면 README, AGENTS, 처리 계약서, 프롬프트, 템플릿, 예시, 테스트가 서로 다른 구조를 말할 수 있습니다.

모든 에이전트는 구조 변경을 감지하면 이 계약서를 체크리스트로 사용하고, 변경한 사람이 동기화까지 완료합니다.

---

## 2. 구조 변경 트리거

| 트리거 | 예시 | 필수 동기화 수준 |
|---|---|---|
| 도메인 키 변경 | `lifeadmin` 신설, 도메인 병합/분리 | Full |
| 기본 폴더 레이아웃 변경 | `04_Archive`, `_dashboard`, `_templates` 역할 변경 | Full |
| Inbox/Archive/Sources 흐름 변경 | `<inbox>`, `<archive>`, `<sources>` 역할 변경 | Full |
| Source Bundle 구조 변경 | `manifest.md` 필드 추가, attachments 정책 변경 | Full |
| 라우팅 규칙 변경 | Domain Intake Gate 값, 확장 도메인 승격 기준 변경 | Full |
| 템플릿 변경 | Status/Log/Weekly/manifest 템플릿 구조 변경 | Targeted |
| Dashboard 진입점 변경 | Startup Cockpit, Status Note 링크 정책, 보드 구성 변경 | Targeted |
| deprecated 경로 발견 | 과거식 inbox/journal/project 폴더 등 | Cleanup + Targeted |

---

## 3. 필수 동기화 대상

Full Sync에서는 아래 문서를 모두 점검하고 필요한 경우 수정합니다.

| 문서 | 역할 | 갱신 조건 |
|---|---|---|
| `README.md` | 최상위 운영 매뉴얼 | 모든 구조 변경 |
| `AGENTS.md` | 에이전트 실행 규칙 | 에이전트 행동, 금지/허용 경로, 도메인 규칙 변경 |
| `harness/config/vault_config.example.yaml` | 도메인 키 → 기본 경로 매핑 | 도메인/운영 폴더 변경 |
| `harness/contracts/inbox_io_contract.md` | 입력/출력 라우팅 계약 | Inbox, Source Bundle, 도메인 라우팅 변경 |
| `harness/contracts/structure_sync_contract.md` | 구조 동기화 계약 | 동기화 대상/트리거 자체 변경 |
| `harness/prompts/process_inbox.md` | 인박스 처리 프롬프트 | 처리 단계, 출력 위치, 검증 의무 변경 |
| `harness/templates/*.md` | 신규 노트 생성 기준 | frontmatter, Evidence, manifest, Status/Log 형식 변경 |
| `harness/schemas/*.md` | manifest/frontmatter 계약 | 메타데이터 필드 변경 |
| `docs/*.md` | 운영·마이그레이션 문서 | setup, migration, dashboard 정책 변경 |
| `examples/` | 가짜 샘플 vault/output | 사용자-facing 구조 예시 변경 |
| `tests/` | 검증 시나리오 | 워크플로우 또는 안전 규칙 변경 |
| `.gitignore` | Private Vault 격리 | 새 private/runtime 폴더가 생긴 경우 |

---

## 4. 동기화 절차

1. **변경 감지**: 변경이 구조 변경인지 판단합니다.
2. **Core/Private 경계 확인**: 공유 가능한 규칙인지, 실제 개인 데이터인지 분리합니다.
3. **영향 범위 매핑**: 필수 동기화 대상 중 영향을 받는 파일을 표시합니다.
4. **문서 패치**: README만 고치지 말고 관련 계약서/프롬프트/템플릿/예시/테스트를 함께 수정합니다.
5. **deprecated 경로 처리**: 신규 출력 대상으로 쓰지 않을 경로를 contract와 config에 반영합니다.
6. **검증**: 예시와 테스트가 새 구조를 따르는지 확인합니다.
7. **보고**: 변경된 문서, 남은 gap, 검증 결과를 짧게 남깁니다.

---

## 5. 기본 레이아웃과 deprecated 경로

기본 레이아웃은 config 예시의 도메인 키로 해석됩니다. 아래 폴더명은 권장 기본값일 뿐이며, 하드코딩 대상이 아닙니다.

```text
00_Inbox/
04_Archive/
05_Sources/
20_Weekly/
25_Monthly/
30_Health/
40_Finance/
50_Family/
60_WorkBoundary/
70_Projects/
80_Learning/
90_YSDA/
95_Retirement/
99_Legacy/
99_System/
_dashboard/
_templates/
```

아래 경로는 신규 작성 대상이 아닙니다.

| Deprecated 경로 | 처리 |
|---|---|
| legacy inbox 폴더 | `inbox` 키가 가리키는 active inbox로 통합 |
| daily/journal 폴더 | `weekly`/`monthly` 운영 단위로 통합 |
| work 폴더 | `work_boundary`로 라우팅 |
| project 폴더 | `projects`로 라우팅 |
| travel 폴더 | `family` 또는 `retirement`로 라우팅 |
| knowledge 폴더 | `learning`으로 라우팅 |
| personal 폴더 | 내용별 canonical 도메인으로 라우팅 |
| root attachments | `<inbox>/attachments`, `<sources>/.../attachments`, `<archive>/<corpus>/attachments`로 제한 |

---

## 6. 완료 기준

Structure Sync는 다음 조건이 모두 만족되어야 완료입니다.

- README, AGENTS, config, contracts, prompt가 서로 다른 라우팅 규칙을 말하지 않습니다.
- 새 구조에서 생성되는 신규 노트가 templates/schemas와 충돌하지 않습니다.
- examples와 tests가 새 구조를 반영합니다.
- `.gitignore`가 private/runtime 데이터를 계속 제외합니다.
- 개인 데이터, 절대 경로, 실명, 실제 건강/금융/가족/회사 기록이 Harness Core에 들어가지 않았습니다.
