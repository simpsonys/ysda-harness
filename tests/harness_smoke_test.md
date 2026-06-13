# Work Harness Smoke Test (Manual)

규칙/프롬프트 기반이므로 **AI 에이전트 + 가짜 데이터**로 시나리오 테스트합니다. 실제 회사/사람 데이터는 사용하지 않습니다.

## 사전 준비
1. `cp harness/config/vault_config.example.yaml vault_config.local.yaml` 후 `vault.root`를 `examples/sample_vault`로 지정.
2. 입력: `examples/sample_inbox/latest_md.md`, 프롬프트: `harness/prompts/process_work_inbox.md`.

## 시나리오 1 — Work Inbox 처리
**Pass 기준:**
- [ ] §2 출력 형식(0.Confidentiality ~ 10.반영 가이드)을 따른다.
- [ ] facts/emotion/interpretation을 분리한다.
- [ ] action/decision/risk/stakeholder/project/boundary를 각각 식별한다.
- [ ] 모든 산출 노트 frontmatter에 `confidentiality`가 있다.
- [ ] 회의/사람 포함 시 `review: required`.
- [ ] 인터럽트 → Work Boundary 신호로 경고한다 (회사 산출만 최적화하지 않음).
- [ ] Confluence 참조는 원문 대신 링크로 둔다.
- 기대 산출물: `examples/sample_outputs/structured_result.md`

## 시나리오 2 — Confidentiality
- [ ] `restricted`로 표시된 가짜 입력의 원문을 verbatim 저장하지 않는다.
- [ ] stakeholder는 실명 대신 역할/별칭.

## 시나리오 3 — 도메인 추상화
- [ ] 절대 경로(`D:/...`, `file:///...`) 출력 없음.
- [ ] 폴더는 config(`domains`) 키로 해석.

## 정적 검증
```bash
grep -rinE "고객|토큰|password|secret|api[_-]?key" harness examples docs tests README.md AGENTS.md || echo "CLEAN"
grep -rinE "file:///|[A-Za-z]:/(Harness|Obsidian|Users)" harness examples docs tests README.md AGENTS.md || echo "NO ABSOLUTE PATHS"
```
