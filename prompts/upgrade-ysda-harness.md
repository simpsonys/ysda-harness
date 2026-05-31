# YSDA 하네스 업그레이드 프롬프트 (Harness Version Upgrade Prompt)

기존 프로젝트에 적용되어 있던 YSDA 하네스 버전(예: v2.8.2)을 중앙의 최신 canonical 규격(예: v2.8.5)에 맞춰 안전하게 부분 판올림할 때 사용하는 복사용 프롬프트입니다.

## 1. 표준 프롬프트

```text
현재 프로젝트 harness 상태를 확인하고 canonical 최신본과 버전 비교해서 차이 나는 부분만 보강해줘.
.ysda-harness/, workflow 문서, .gitignore, ysdadev façade를 확인하고, 전체 덮어쓰기 말고 diff만 적용해줘.
제품 기능 변경·push 금지, 결과는 한국어로 compact하게.
```
