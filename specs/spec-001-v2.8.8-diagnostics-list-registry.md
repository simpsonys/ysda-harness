# Spec-001 — v2.8.8 diagnostics and registry-backed list

## 목표
YSDA Harness v2.8.8에서 `ysdadev` 명령 목록 drift를 방지하고, 문제 발생 시 다음 AI/code-assist 세션에 바로 전달 가능한 진단 번들을 표준화한다.

## 범위
- Common/Init/Existing 표준 문서를 v2.8.8로 동기화한다.
- `ysdadev list`는 execution registry에서 렌더링한다.
- `ysdadev list --json`은 같은 registry를 JSON으로 노출한다.
- `diagnose`, `log collect`, `log summarize <bundle>` 명령을 추가한다.
- raw diagnostic bundle은 `.ysda-harness/run/diagnostics/` 아래 transient ignored path에만 생성한다.
- redaction 후 `diagnostic-summary.md`, `fix-request-prompt.md`를 생성한다.

## 비범위
- remote push.
- device/OS/private/user-data log 자동 수집.
- 제품 기능 추가.
- arbitrary filesystem log discovery.

## 수용 기준
- 모든 visible registry command가 `ysdadev list`와 `ysdadev list --json`에 표시된다.
- `.ysda-harness/devtool.json` 및 `.ysda-harness/devtool.md`가 registry와 drift 나면 테스트가 실패한다.
- `ysdadev diagnose`가 `manifest.json`, `diagnostic-summary.md`, `fix-request-prompt.md`를 포함한 bundle을 생성한다.
- redaction 테스트에서 token/password/API key/home path fragment가 평문으로 남지 않는다.
- unknown command는 명확히 실패하고 fallback command를 invent하지 않는다.
