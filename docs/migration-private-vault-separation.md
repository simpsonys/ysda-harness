# Migration: Private Vault Separation

## 왜 분리하는가 (Why)
이 저장소는 MVP 안정화 기간 동안 **재사용 가능한 Harness 규칙**과 **개인 사적 노트(Daily/Health/Finance/Family/WorkBoundary/Retirement 등)** 를 한곳에 두고 실제 데이터로 검증해 왔습니다. 이제 harness가 충분히 안정화되어, 공유 가능한 운영 레이어(Harness Core)와 절대 공유하면 안 되는 사적 데이터(Private Vault)를 분리합니다.

목표 모델:
```
YSDA-Life-Harness/   # 재사용 가능한 harness core, 공유 가능, 개인 데이터 없음
YSDA-Life-Vault/     # 실제 사적 Obsidian 볼트, 공유 금지
```

## 무엇이 이동/추가되었는가 (What moved & was added)
재사용 자산을 깨끗한 사본으로 `harness/` 등에 정리했습니다 (원본 볼트 폴더는 런타임 데이터로 그대로 보존).

- `harness/contracts/inbox_io_contract.md` ← `99_System/contracts/` (inknote frontmatter·절대경로 제거, 도메인 키 추상화)
- `harness/prompts/process_inbox.md` ← `99_System/prompts/` (동일 정제)
- `harness/templates/*` ← `_templates/*` (그대로, 이미 개인 데이터 없음)
- `harness/schemas/*` (신규: manifest / note frontmatter 스키마 문서화)
- `harness/workflows/inbox_processing.md` (신규: 워크플로우 정의)
- `harness/config/vault_config.example.yaml` (신규: 도메인→경로 매핑 샘플)
- `harness/scripts/README.md` (신규: Markdown-first, 기본 스크립트 없음)
- `examples/sample_vault`, `examples/sample_inbox`, `examples/sample_outputs` (신규: 가짜 데이터 샘플)
- `docs/`, `tests/` (신규: 본 문서, 체크리스트, 스모크 테스트)
- 루트: `README.md`/`AGENTS.md` 정제, `CHANGELOG.md`/`ROADMAP.md`/`STATUS.md` 신규
- `.gitignore`: 사적 볼트 데이터 및 로컬 런타임 파일 제외하도록 갱신

## 무엇이 남는가 (What remains, git-ignored)
실제 사적 데이터는 **삭제하지 않고** 그대로 디스크에 두되 git 추적에서 제외합니다 (Obsidian 워크플로우 무중단):
- `00_Inbox/`, `05_Sources/`, `20_Weekly/`, `25_Monthly/`
- `30_Health/`, `40_Finance/`, `50_Family/`, `60_WorkBoundary/`, `70_Projects/`, `80_Learning/`, `90_YSDA/`, `95_Retirement/`, `99_Legacy/`
- `_dashboard/`, `_templates/`(런타임 사본), `99_System/`(런타임 사본), `attachments/`
- `.obsidian/`, `.omx/`, `.claude/`

> 정식 분리(별도 `YSDA-Life-Vault/` repo로 이주)를 원하면, 위 폴더들을 새 볼트 디렉터리로 옮긴 뒤 `vault_config.local.yaml`의 `vault.root`를 그 경로로 지정하면 됩니다. 본 단계에서는 안전을 위해 이동 대신 git-ignore로 격리했습니다.

## 로컬 vault 경로 매핑 설정 (How to configure)
```bash
cp harness/config/vault_config.example.yaml vault_config.local.yaml
# vault.root 와 domains[*].path 를 실제 볼트에 맞게 수정
```
`vault_config.local.yaml`은 `.gitignore` 대상이며 절대 커밋하지 않습니다. 도메인 폴더명 변경/추가는 이 파일의 매핑만 고치면 되고, harness 규칙은 도메인 **키**로 동작합니다.

## 사적 데이터 잔존 검증 (How to verify no private data remains)
공유 영역(`harness/ examples/ docs/ tests/ README.md AGENTS.md`)에 개인 데이터가 없는지 확인:
```bash
grep -rinE "을왕리|페낭|파트장|통관|음주|무호흡|인센티브|simpsonys|youngsoo" \
  harness examples docs tests README.md AGENTS.md || echo "CLEAN"

grep -rinE "file:///|[A-Za-z]:/(Harness|Obsidian|Users)" \
  harness examples docs tests README.md AGENTS.md || echo "NO ABSOLUTE PATHS"
```
또한 `git status`로 사적 폴더가 추적 대상에 포함되지 않는지 확인하십시오. 자세한 항목은 `docs/harness-core-checklist.md` 참조.
