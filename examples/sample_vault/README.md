# sample_vault (FAKE DATA)

이 폴더는 Harness 동작을 검증하기 위한 **완전히 가공된 가짜 볼트**입니다.
실제 개인 정보(건강 수치, 금액, 가족 정보, 회사 사건)는 들어 있지 않습니다.

기본 도메인 레이아웃의 축약 예시이며, 페르소나는 가상의 "샘플 사용자"입니다.
`_dashboard/life_dashboard.md`는 Startup Cockpit의 `Today / Next 3 / Attention` 분리 예시를 보여줍니다.

```
sample_vault/
├─ _dashboard/life_dashboard.md
├─ 20_Weekly/2026-W24.md
├─ 30_Health/🩺_Health_Status.md
├─ 30_Health/🩺_Health_Log.md
└─ 40_Finance/💸_Finance_Status.md
```

테스트 방법은 `../../tests/harness_smoke_test.md`를 참조하십시오.
