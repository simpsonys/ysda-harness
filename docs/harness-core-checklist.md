# Harness Core Validation Checklist

공유(commit/push) 전에 Work Harness Core가 기밀/개인 데이터로부터 깨끗한지 확인합니다.

## 1. 기밀/개인 데이터 부재
- [ ] 실고객 데이터 없음.
- [ ] 임직원 개인정보(실명·연락처·신상) 없음 — 예시는 역할/별칭만.
- [ ] 미공개 제품 상세·기밀 지표·법무 민감 자료 없음.
- [ ] 자격증명/토큰/비밀키, 민감 내부 URL 본문 없음.
- [ ] 실제 회사 문서 원문(verbatim) 없음.
- [ ] Life Harness 개인 사적 내용이 복사돼 있지 않음.

## 2. 하드코딩 경로 부재
- [ ] `D:/...`, `file:///...` 절대 경로 없음.
- [ ] 도메인은 폴더명이 아닌 키로 참조.

## 3. 샘플은 가짜 데이터
- [ ] `examples/` 전부 `confidentiality: public_sample` 가짜 데이터.
- [ ] 각 샘플에 "SAMPLE / 가짜 데이터" 표기.

## 4. Confidentiality
- [ ] 모든 템플릿/예시 frontmatter에 `confidentiality` 존재.
- [ ] `people`/`stakeholder`는 기본 `sensitive`.
- [ ] `.gitignore`가 `*.sensitive.md`, `*.restricted.md`, `vault/`, `private/`, `exports/`, `transcripts/`, `recordings/`, `vault_config.local.yaml` 차단.

## 5. 문서/구조 동기화
- [ ] README/AGENTS/config/contracts/prompts/templates/schemas/examples/tests 동기화.
- [ ] 도메인→경로 매핑 존재(`vault_config.example.yaml`).

## 6. 테스트/검증
- [ ] `tests/harness_smoke_test.md` 시나리오 통과.
- [ ] 아래 정적 grep CLEAN.

## 빠른 검증
```bash
grep -rinE "고객|임직원실명|토큰|password|secret|api[_-]?key|restricted-content" \
  harness examples docs tests README.md AGENTS.md || echo "CLEAN"
grep -rinE "file:///|[A-Za-z]:/(Harness|Obsidian|Users)" \
  harness examples docs tests README.md AGENTS.md || echo "NO ABSOLUTE PATHS"
```
