# YSDA 하네스 신규 프로젝트 초기화 프롬프트 (Greenfield Init Prompt)

아무것도 없는 빈 상태(Greenfield)에서 새로운 프로젝트를 만들 때 AI 에이전트에게 입력하는 프롬프트 규격입니다.

## 1. 표준 단축 프롬프트 (기본형)

```text
이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘. 다운로드 가능한 산출물이 있는 프로젝트면 CI/CD artifact retention 정책도 필요한 최소 수준으로 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```

---

## 2. 외부 프로젝트 환경 참조용 프롬프트 (상세형)

본 저장소의 외부 경로에서 신규 프로젝트를 초기화할 때는 다음 변수를 기입하여 실행을 통제하십시오:

```text
Harness standard: <standards/ysda-project-init-harness-standard.md 파일의 로컬 절대 경로>
Local: <신규 생성할 프로젝트 로컬 디렉터리 경로>
Git: <원격 Git 주소 또는 None>
Purpose: <프로젝트가 만들고자 하는 기능과 도메인 성격 설명>

이 프로젝트를 현재 YSDA Harness Standard 기준으로 초기화해줘.
프로젝트 성격을 파악해서 필요한 workflow 문서와 owner용 ysdadev command façade까지 준비해줘. 다운로드 가능한 산출물이 있는 프로젝트면 CI/CD artifact retention 정책도 필요한 최소 수준으로 준비해줘.
제품 기능 구현은 아직 하지 말고, 결과는 한국어로 compact하게 요약해줘.
```
