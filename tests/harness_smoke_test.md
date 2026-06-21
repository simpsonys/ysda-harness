# Harness Smoke Test (Manual)

이 harness는 코드가 아니라 규칙/프롬프트 기반이므로, 검증은 **AI 에이전트를 사용한 수동 시나리오 테스트**로 수행합니다. 어떤 단계에서도 실제 개인 데이터를 사용하지 마십시오 — `examples/`의 가짜 데이터만 사용합니다.

## 사전 준비
1. `vault_config.example.yaml`를 복사해 로컬 config를 만든다 (테스트에서는 `examples/sample_vault`를 `vault.root`로 지정).
2. `examples/sample_inbox/latest_md.md`를 입력으로 사용한다.

## 시나리오 1 — Inbox 처리 (텍스트)
입력: `examples/sample_inbox/latest_md.md`
에이전트에게: `harness/prompts/process_inbox.md`를 시스템 프롬프트로 적용하고 "inbox 정리해줘" 실행.

**Pass 기준:**
- [ ] §3 출력 형식(Facts/Feelings/Interpretations/Actions/...)을 그대로 따른다.
- [ ] Source Bundle 경로/파일(`source.md`, `extracted.md`, `manifest.md`)을 제안한다.
- [ ] `manifest.md`에 `domain_intake` + `lifeadmin_candidate` 필드가 모두 채워진다.
- [ ] 업무→수면 침해 신호를 Risk/경고로 식별한다 (가치 우선순위 준수).
- [ ] 결과가 자연스러운 한국어다 (기술 용어는 영어 허용).
- [ ] 결론이 Source Bundle로 역추적 가능하게 링크된다.
- 기대 산출물 비교: `examples/sample_outputs/`

## 시나리오 2 — 도메인 추상화
- [ ] 에이전트가 절대 경로(`D:/...`, `file:///...`)를 출력하지 않는다.
- [ ] 폴더 경로는 config(`domains` 매핑)에서 해석하며, 키(`health` 등)로 참조한다.

## 시나리오 3 — Intake Gate / 확장 가드레일
입력에 "PowerToys 단축키" 메모 포함됨.
- [ ] `learning` 레퍼런스로 라우팅(또는 확장 후보로 표시)한다.
- [ ] 확장 후보가 3개 미만이면 독립 도메인을 신설하지 않는다.

## 시나리오 4 — Startup Cockpit
입력: `examples/sample_vault/_dashboard/life_dashboard.md`
- [ ] `Today`, `Next 3`, `Attention`이 분리되어 있다.
- [ ] 사용자 화면에 내부 상태값(`fresh`, `stale`)이 주요 문구로 노출되지 않는다.
- [ ] 갱신 시각은 `Last updated ...` 형식으로 표시된다.
- [ ] 샘플 내용은 모두 가짜 데이터다.

## 정적 검증 (Static checks)
- [ ] `harness/`, `examples/`, `docs/`, `tests/` 어디에도 실제 개인 데이터가 없다 (아래 grep).
- [ ] 하드코딩된 절대 vault 경로가 없다.

```bash
# 개인 데이터 마커 스캔 (harness core 영역)
grep -rinE "을왕리|페낭|파트장|통관|음주|무호흡|인센티브|simpsonys|youngsoo" harness examples docs tests README.md AGENTS.md \
  | grep -vE "docs/(harness-core-checklist|migration-private-vault-separation)\.md|tests/harness_smoke_test\.md" \
  || echo "CLEAN"

# 절대 경로 스캔
grep -rinE "file:///|[A-Za-z]:/(Harness|Obsidian|Users)" harness examples docs tests README.md AGENTS.md \
  | grep -vE "docs/(harness-core-checklist|migration-private-vault-separation)\.md|tests/harness_smoke_test\.md" \
  || echo "NO ABSOLUTE PATHS"

# 사용자-facing cockpit 문구 스캔
grep -rinE '(fresh|stale) ·' examples docs README.md AGENTS.md harness || echo "NO INTERNAL STATUS PILLS"
```
