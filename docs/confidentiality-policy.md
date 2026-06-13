# Confidentiality Policy

Work Harness는 기밀을 보호하고 불필요한 민감 정보 저장을 피합니다. 이 정책은 모든 노트·예시·산출물에 적용됩니다.

## 등급 (Levels, 낮음 → 높음)
| 등급 | 의미 | 저장/공유 |
| :--- | :--- | :--- |
| `public_sample` | 가짜/정제된 데이터만 | 공유 repo·examples 가능 |
| `personal_work` | 개인 업무 관리 내용(경계/포커스 등) | 로컬 vault, 공유 금지 |
| `internal` | 일반적인 내부 업무 내용 (**기본값**) | 로컬 vault, 공유 금지 |
| `sensitive` | 민감한 회사/프로젝트/사람 상세 | 로컬 vault, 취급 주의 |
| `restricted` | 외부 도구·공유 repo로 복사 금지 | 최소 구조만, verbatim 보존 금지 |

기본값은 `vault_config`의 `default_confidentiality`(=`internal`). 민감도가 모호하면 **보수적으로 상위 등급 + `review: required`**.

## 저장 금지 / 최소화 대상
- 실고객 데이터, 임직원 개인정보(과도한 신상).
- 미공개 제품 상세, 자격증명/토큰/비밀키.
- 민감 맥락의 내부 URL(본문 저장 금지 — 링크/식별자만).
- 기밀 지표, 법무/컴플라이언스 민감 자료.
- 사내 기밀 문서 원문(로컬 전용 의도가 명확한 경우 외 verbatim 금지).

## 운영 규칙
1. **민감도 우선 판정**: 입력 분석 전에 등급을 정한다.
2. **사람 정보**: `stakeholder_note`/`people`는 기본 `sensitive`, 실명 대신 역할/이니셜/별칭.
3. **공식 시스템 우선**: 원문은 Jira/Confluence/사내 스토리지에 두고 harness는 링크로 참조.
4. **restricted 취급**: 요약·결정·액션 등 운영 최소 구조만. 원문 transcript/문서 본문 금지.
5. **샘플 생성**: 공유 예시는 반드시 새 가짜 데이터로 재작성(복사 금지) → `public_sample`.
6. **안전망**: `.gitignore`가 `*.sensitive.md`, `*.restricted.md`, `vault/`, `private/`, `exports/`, `transcripts/`, `recordings/` 등을 차단한다.

## 위반 시
- 민감 정보가 harness core(공유 영역)에 들어갔다면 즉시 제거하고 히스토리 정리(필요 시 재작성).
