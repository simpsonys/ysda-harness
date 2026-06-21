# Harness Core Validation Checklist

공유(commit/push) 전에 Harness Core가 개인 데이터로부터 깨끗한지 확인하는 체크리스트입니다.

## 1. 개인 데이터 부재 (No private data)
- [ ] 실명/계정/이메일이 없다 (`simpsonys`, `youngsoo` 등).
- [ ] 건강 상세(수면 무호흡, 음주, 무릎 등 실제 기록)가 없다.
- [ ] 금융 금액/종목/세무 실수치가 없다.
- [ ] 가족 사적 정보가 없다.
- [ ] 회사/직책 관련 실제 사건(파트장 사건 등)이 없다.
- [ ] 실제 Daily/Weekly 개인 기록 본문이 예시로 들어가 있지 않다.
- [ ] 여행/은퇴 실제 계획 지명·금액(을왕리, 페낭 등)이 없다.

## 2. 하드코딩 경로 부재 (No hard-coded vault path)
- [ ] `D:/...`, `file:///d:/...` 같은 절대 경로가 없다.
- [ ] 도메인은 폴더명이 아닌 **키**(`health`, `finance`, …)로 참조된다.

## 3. 샘플은 가짜 데이터 (Sample files use fake data)
- [ ] `examples/`의 모든 노트가 가공된 가짜 데이터다.
- [ ] 각 샘플에 "SAMPLE / 가짜 데이터" 표기가 있다.

## 4. 문서 동기화 (Docs updated)
- [ ] `README.md`가 Harness Core vs Private Vault, 폴더 의미, 워크플로우를 설명한다.
- [ ] `AGENTS.md`에 운영 규칙(언어 한국어 기본, 개인 데이터 비노출, 도메인 추상화 등)이 반영됐다.
- [ ] 구조 변경 시 README/AGENTS/contracts/prompts/templates/schemas/examples/tests가 함께 갱신됐다.
- [ ] `harness/contracts/structure_sync_contract.md`가 최신 동기화 대상과 완료 기준을 담는다.
- [ ] `docs/obsidian_startup_dashboard_setup.md`와 sample dashboard가 `Today / Next 3 / Attention` 분리 원칙을 반영한다.

## 5. 도메인 경로 매핑 존재 (Domain path mapping)
- [ ] `harness/config/vault_config.example.yaml`이 존재하고 도메인→경로 매핑을 담는다.
- [ ] 실제 `vault_config.local.yaml`은 `.gitignore` 대상이다.

## 6. 테스트/검증 (Tests or manual verification)
- [ ] `tests/harness_smoke_test.md`의 시나리오가 통과한다.
- [ ] 정적 grep 검증(개인 데이터/절대 경로)이 CLEAN이다.

## 7. Work Harness 파생 경로 문서화
- [ ] `README.md`에 `ysda-work-harness` 등 파생 harness 생성 방법이 문서화돼 있다.

## 빠른 검증 명령
```bash
grep -rinE "을왕리|페낭|파트장|통관|음주|무호흡|인센티브|simpsonys|youngsoo" \
  harness examples docs tests README.md AGENTS.md \
  | grep -vE "docs/(harness-core-checklist|migration-private-vault-separation)\.md|tests/harness_smoke_test\.md" \
  || echo "CLEAN"
grep -rinE "file:///|[A-Za-z]:/(Harness|Obsidian|Users)" \
  harness examples docs tests README.md AGENTS.md \
  | grep -vE "docs/(harness-core-checklist|migration-private-vault-separation)\.md|tests/harness_smoke_test\.md" \
  || echo "NO ABSOLUTE PATHS"
grep -rinE '(fresh|stale) ·' \
  harness examples docs tests README.md AGENTS.md || echo "NO INTERNAL STATUS PILLS"
git status --porcelain | grep -E "^\?\?|^ M" | grep -vE "^...(harness/|examples/|docs/|tests/|README|AGENTS|CHANGELOG|ROADMAP|STATUS|\.gitignore)" \
  && echo "REVIEW: non-core paths staged" || echo "ONLY CORE TRACKED"
```
