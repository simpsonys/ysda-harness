---
type: harness_contract
name: inbox_io_contract
status: stable
---

# Inbox Input/Output 처리 계약서 (inbox_io_contract.md)

이 문서는 사용자가 입력한 raw memo(`<inbox>/latest_md.md` 또는 모바일 입력)를 AI 에이전트가 처리할 때 준수해야 하는 입출력(I/O) 규약 및 라우팅 규칙을 정의합니다. 핵심 원칙은 `<inbox>/`를 처리 대기열로만 두고, 처리 완료 자료는 `<sources>/`의 Source Bundle로 아카이브하는 것입니다.

> **도메인 추상화 규칙**: 본 계약서는 도메인을 `health`, `finance`, `family`처럼 **키(key)** 로 참조합니다. 실제 폴더 경로(`30_Health` 등)는 `vault_config.local.yaml`의 `domains` 매핑에서 해석됩니다. 아래에 등장하는 `30_Health`, `40_Finance` 등은 기본 레이아웃의 예시일 뿐이며, 하드코딩된 절대 경로가 아닙니다.

---

## 1. 입력 규칙 (Input Specification)

*   **입력 소스**: `<inbox>/latest_md.md` 파일에 기록된 자유로운 텍스트, 감정 표현, 사실 나열 등.
*   **상태 정의**:
    *   `raw`: 분석 및 처리가 아직 진행되지 않은 원래 상태의 메모.
    *   `processed`: 분석 완료 후 `<sources>/`의 Source Bundle로 안전하게 보관되고, 대상 노트까지 라우팅된 상태.
*   **입력 도구 비중 최소화**: 외부 캡처 도구(필기 앱, 노트 앱, 챗봇, 모바일 메모 등)는 단지 캡처 도구입니다. 폴더 구조를 입력 도구별로 과설계하지 말고, 내용 중심으로 라우팅합니다.
*   **허용 입력 타입**: markdown, plain text, image, screenshot, spreadsheet, CSV / TSV, PDF, exported report, notification capture, chat transcript.
*   **Inbox queue rule**: `<inbox>/`는 미처리 입력만 두는 공간입니다. `<inbox>/processed`는 운영상 사용하지 않습니다. 단, `<inbox>/tmp/` 폴더 하위의 `.md` 파일들은 임시 저장소로 간주되어 분석 및 정리 대상에서 예외 처리(Ignore)됩니다.
*   **Deprecated folder rule**: 과거식 inbox, journal, work, project, travel, knowledge, personal 폴더는 신규 출력 대상으로 사용하지 않습니다. 내용이 발견되면 Domain Intake Gate를 통과시켜 canonical 도메인 키로 이관합니다.

## 1A. Artifact Source Policy

| 용어 | 정의 | 필수 규칙 |
| :--- | :--- | :--- |
| **Original Artifact** | 사용자가 제공한 원본 파일 | 삭제 금지. Source Bundle의 `attachments/`에 보관 |
| **Extracted Raw Markdown** | 원본 아티팩트를 AI가 읽기 위해 추출한 마크다운 | `extracted.md`에 저장. 원본 링크 필수, OCR/시각 판독 불확실성 명시 |
| **Processed Note** | Status, Log, Weekly, Monthly, Dashboard, Action, Risk 등 | `<sources>`의 `source.md`, `extracted.md`, `manifest.md`로 역추적 가능해야 함 |
| **Evidence Link** | 결론의 근거를 검증할 수 있는 링크 | 사용자 검증 가능성이 최우선 |
| **Source Archive** | 원본과 파생 raw 자료를 보관하는 공간 | `<sources>/YYYY/YYYY-MM/YYYYMMDD_HHMM_domain_short-topic/` 구조 유지 |
| **Standing Reference Archive** | 처리 이벤트가 아니라 계속 남길 원본 코퍼스 | `<archive>/<corpus>/` 구조 유지. Source Bundle과 혼동 금지 |

### 권장 보관 구조

```text
<inbox>/
├─ latest_md.md
├─ raw/
└─ attachments/

<sources>/
└─ YYYY/
   └─ YYYY-MM/
      └─ YYYYMMDD_HHMM_domain_short-topic/
         ├─ source.md
         ├─ extracted.md
         ├─ manifest.md
         └─ attachments/
            └─ original-or-renamed-attachment.ext

<archive>/
├─ corpus-name/
└─ README.md
```

### 파일명 규칙
*   **Source Bundle 폴더**: `YYYYMMDD_HHMM_<domain>_<short-topic>`
*   **Source note**: `source.md`
*   **Extracted note**: `extracted.md`
*   **Manifest**: `manifest.md`
*   **Original Artifact**: `YYYYMMDD_HHMM_<domain>_<short-topic>.<ext>` 권장

---

## 2. 라우팅 규칙 (Output Routing Rules)

분석된 정보의 크기와 성격에 따라 다음 경로로 라우팅을 수행합니다. (경로는 도메인 키로 표기하며 실제 폴더는 config에서 해석)

| 분류 | 조건 | 라우팅 대상 (도메인 키) | 규칙 |
| :--- | :--- | :--- | :--- |
| **Weekly (기본)** | 주간 기준 회고 및 일별 통합 기입 | `weekly/YYYY-Www.md` | **기본 운영 단위.** 주간 리뷰 상단의 `주간 캘린더` 표 및 하단 메모 영역에 일 단위 Facts/Feelings/Metrics를 직접 통합 기입. |
| **Monthly (기본)** | 월간 흐름 및 거시적 회고 | `monthly/YYYY-MM.md` | **기본 운영 단위.** 월간 리뷰 상단의 `월간 캘린더 요약` 표 및 본문 영역에 주간/월별 추세 요약 기입. |
| **Domain Note** | 특정 영역의 정보 (Status/Log/Principle/Decision) | 도메인별 폴더 하위 지정 파일 | **도메인 통합 패스 필수.** 최신 요약(Status), 관찰 누적(Log), 안정 원칙(Principle), 시점 판단(Decision)으로 이원화 관리. |
| **action_board** | 작고 구체적인 실행 항목 | `dashboard/action_board.md` | 프로젝트 백로그를 배제하고 Life OS 단위의 핵심 Actions 및 이번 주 실행 항목 위주로 누적. |
| **risk_board** | 탐지된 리스크 신호 및 대응방안 | `dashboard/risk_board.md` | 리스크가 크지 않다면 리스트에 한 줄로 누적하고, 치명적인 리스크만 개별 파일로 분리하여 보드에 링크. |
| **life_dashboard** | 현재 포커스 및 핵심 지표 | `dashboard/life_dashboard.md` | 이번 주 핵심 기준, 수면/건강 리스크, 회사 업무 리스크 등 핵심 상태를 동기화. 도메인별 진입점은 랜덤 요약이 아니라 각 **Status Note 링크**를 우선 사용. |
| **startup_cockpit** | 매일 열리는 첫 화면 | `dashboard/life_dashboard.canvas` 또는 fallback `dashboard/life_dashboard.md` | `Today`, `Next 3`, `Attention`을 분리하고, 내부 상태값 대신 `Last updated` 같은 사용자-facing 문구를 사용. |
| **review_board** | 작성된 주간/월간/도메인 회고 링크 | `dashboard/review_board.md` | 새로 생성된 Weekly/Monthly Review 및 Domain Note(Status, Principle 등) 파일의 링크를 보드에 추가하여 추적 가능하게 함. |

---

## 3. 세부 처리 규칙

### A. Action Item 처리 기준
1.  **작은 Action Item**:
    *   개별 마크다운 파일을 만들지 않습니다.
    *   `dashboard/action_board.md`의 `## Open Actions`에 `- [ ] [YYYY-MM-DD] 태스크 내용 (@도메인)` 형식으로 추가합니다.
    *   세부 개발 백로그나 프로젝트 내부 태스크는 action_board에 넣지 말고, 해당 `projects/` 노트의 `## 미해결 이슈` 섹션에 수립합니다.
2.  **큰 Action Item (프로젝트 수준 또는 장기 실행)**:
    *   `templates/action_template.md`를 사용해 독립된 파일을 생성합니다.
    *   생성 위치: 관련 도메인 폴더 (예: `projects/` 또는 `health/`).
    *   `dashboard/action_board.md`에는 해당 파일 링크(`[[Action-파일명]]`)를 걸어 관리합니다.

### B. Decision / Risk 처리 기준
1.  **일반 리스크 신호**:
    *   `dashboard/risk_board.md` 내에 리스트로 추가하여 관리합니다.
2.  **중대한 의사결정(Decision) 및 치명적인 리스크(Risk)**:
    *   각각 `templates/decision_template.md`, `templates/risk_template.md`를 기반으로 개별 노트를 생성합니다.
    *   생성 위치: 관련 도메인 폴더 또는 리스크 폴더.
    *   대시보드(`life_dashboard.md`, `risk_board.md` 등)에는 생성된 파일의 내부 링크(`[[Decision-제목]]`, `[[Risk-제목]]`)를 걸어 추적합니다.
    *   입장 변화가 생기면 기존 Decision을 덮어쓰지 않고 새로운 Decision 노트를 추가 생성하여 이력을 보존합니다.

### C. Daily 파일 완전 배제 및 Weekly/Monthly 직접 기입 정책
1.  **Daily 일지 파일은 일체 신규 생성하지 않습니다.**
2.  사용자의 일일 메모, 사실, 기분, 지표 등은 해당 주차의 주간 리뷰(`weekly/YYYY-Www.md`) 파일 상단에 있는 **주간 캘린더** 표 및 일자별 메모 섹션에 곧바로 기입합니다.
3.  주간 리뷰와 월간 리뷰(`monthly/YYYY-MM.md`)가 시스템의 기본 운영 주기가 되며, 이에 따른 요약 및 흐름 추적을 수행합니다.

### D. 도메인 통합 패스 (Domain Integration Pass) 및 도메인 운영 모델 (Domain Operating Model)
1.  주간 리뷰 또는 월간 리뷰를 신설/갱신한 직후, 에이전트는 관련 도메인 폴더를 검토합니다.
2.  각 도메인은 성격에 따라 다음 6종류의 노트로 구성 및 분리하여 관리합니다.
    *   **Status Note**: 항상 최신 상태를 보여주는 mutable 요약 노트 (예: `<Emoji>_Health_Status.md`)
    *   **Log Note**: 날짜별 사건/관찰의 흐름을 누적 기입하는 append-only 표 형식의 노트 (예: `<Emoji>_Health_Log.md`)
    *   **Principle Note**: 삶의 원칙, 기준, 헌법, 철학을 고정하여 보존하는 stable note
    *   **Decision Note**: 특정 시점의 중대 판단 기록으로, 과거 기록 보존을 위해 새 결정 시 덮어쓰지 않고 새로운 Decision 노트를 생성.
    *   **Risk Note**: 독립 추적이 필요한 중대 리스크 노트
    *   **Topic/Project Note**: 특정 프로젝트 또는 도메인 산하 세부 주제 상세 노트
3.  에이전트는 특정 도메인에 신규 정보를 반영할 때, 반드시 해당 도메인의 **Status Note**와 **Log Note**의 존재 여부를 확인하여 없으면 신규 생성하고 이미 존재하면 즉시 갱신/Log에 append합니다.
4.  Status Note는 첫 화면에서 상태를 읽을 수 있도록 최상단에 표 또는 Mermaid를 두고, 최하단에 `## 수집 근거 (Evidence)` 섹션을 유지해야 합니다.
5.  Log Note는 append-only 원칙을 지키며, 각 행에 가능한 한 출처 링크를 남깁니다. 출처는 `<sources>/.../source.md`, `extracted.md`, `manifest.md`를 우선 사용합니다. 출처가 불명확하면 `(source 확인 필요)`를 명시합니다.
6.  프로젝트의 경우, 반드시 `projects/[프로젝트명].md` 형식으로 개별 프로젝트 노트를 생성/갱신하여 누적 관리하고 대시보드에 링크합니다.
7.  프로젝트 노트는 최소한 `Overview`, `Purpose`, `Current status`, `Life value`, `Energy cost`, `Risks`, `Continue criteria`, `Stop criteria`, `Recent log`, `Backlog`를 포함해야 합니다.

### D-0. 도메인 인테이크 게이트 및 진화 정책 (Domain Intake Gate & Evolution Contract)
1. **입력 누락 방지**: 유용한 삶의 정보(생활 행정, 물류, 가전/장비 사양 등)는 적절한 도메인이 존재하지 않는다는 이유로 무단 누락, 무시 또는 무기한 보류해서는 안 됩니다.
2. **도메인 미스매치 처리**: 매칭되는 최상위 도메인이 모호한 입력이 들어오면 즉시 **도메인 인테이크 게이트**를 활성화하고, 다음 의사결정 체인을 따릅니다:
   * **기존 참조물 병합**: 이미 존재하는 참조 노트가 있다면 해당 파일 내부 섹션/표로 병합합니다.
   * **레퍼런스 신설**: 기존 도메인 내부에 새로운 참조물 노트를 생성합니다.
   * **최소 지속 가능한 구조 제안**: 기존 도메인으로 수용이 도저히 불가능한 경우에만 도메인 신설 정책 및 승격 요건에 맞춰 최상위 도메인 신설을 Propose합니다.
3. **소스 전용 보존(Source-only Archive)**: 입력의 운영상 가치가 현저히 낮거나, 내용이 전혀 없는 빈 템플릿 문서인 경우에 한해 소스 번들로만 보존하고 mutable 노트를 생성하지 않습니다. 단, 빈 템플릿이 재사용성이 매우 높은 핵심 워크플로우를 포함한다면 예외로 합니다.
4. **일차적 참조물 승격**: 개인 행정, 신원 정보, 물류, 가전/장비 관리 및 일상생활 운영 노트는 유효한 일차적 참조 대상(First-class reference)으로 인정됩니다.
5. **확장 도메인 승격 검증 절차 (LifeAdmin Guardrail)**:
   * 에이전트는 인박스 정리 시 입력 정보가 **확장 후보 카테고리**(개인신원, 가정행정, 장비스펙, 보험보증, 의사결정비교, 교통물류, 행정링크, 법률세무참조 등)에 속하는지 검증합니다.
   * 입력 정보가 후보군에 속할 경우, 소스 번들 `manifest.md` 내에 `lifeadmin_candidate` 메타데이터를 누락 없이 작성하고 후보 카운트에 더합니다.
   * 독립 후보군이 **3개 이상**이 되거나 기존 도메인의 레퍼런스가 무관한 항목들로 과도하게 누적되어 Junk drawer화 될 때, 에이전트는 정리 결과를 보고할 때 확장 도메인(예: `lifeadmin`) 독립 생성을 승격 제안(Trigger)해야 합니다.

### D-1. 생활형 레거시 / 확장 후보 라우팅 보완 (임시 라우팅 규칙)
독립 확장 도메인이 신설되기 전까지, 확장 성격의 임시 라우팅은 다음 도메인 키로 고수합니다:
1.  **가족 행정 및 신원 정보**: `family` 도메인의 생활/행정 레퍼런스 노트에 요약 기입/병합.
2.  **가정 기기, 가전 스펙 및 장비 관리**: `family` 도메인의 생활/운영 레퍼런스 노트에 요약 기입/병합.
3.  **출퇴근 물류 및 교통 편의**: `work_boundary` 도메인의 통근/셔틀 레퍼런스 노트로 라우팅.
4.  **단축키, 유틸리티, 생산성 툴 가이드**: `learning` 도메인의 도구 레퍼런스 노트로 라우팅.
5.  **세무, 자산 배당 및 절세 정보**: `finance` 도메인(장기투자 레퍼런스 또는 독립 자산 리스크/디시전 파일)으로 라우팅.
6.  **여행 답사 및 은퇴 준비 물류**: `retirement` 도메인으로 라우팅 (가족 회복 관련 물류가 주가 될 시 `family` 병행).
7.  **내용이 빈 비교표 또는 실질 가치가 없는 템플릿**: `Source-only Archive`로 분류 (이유 기재 필수).

### E. 비텍스트 아티팩트 처리 규칙
1.  입력이 이미지, 스크린샷, PDF, 스프레드시트, 첨부파일이면 먼저 **입력 타입을 탐지**합니다.
2.  처리 완료 시 해당 입력 하나당 **하나의 Source Bundle**을 `<sources>/` 아래에 생성합니다.
3.  `source.md`에는 원본 사용자 입력을 보존합니다.
4.  `latest_md.md`가 이미지나 첨부파일을 참조하면, 참조된 파일을 bundle의 `attachments/`에 복사/이동합니다.
5.  `source.md` 안의 이미지 링크는 `![](attachments/파일명.ext)` 형태의 상대경로로 다시 써서 Obsidian 렌더링을 유지합니다.
6.  구조가 복잡하거나 비텍스트 입력을 해석해야 하면 `extracted.md`를 생성합니다.
7.  `extracted.md` frontmatter에는 최소한 `type`, `domain`, `source_type`, `artifact_refs`, `extraction_status`, `processed_into`가 들어가야 합니다.
8.  `manifest.md`에는 `source_id`, `created_at`, `original_inbox_path`, `attachment_paths`, `extracted_path`, `processed_into`, `status`가 들어가야 합니다.
9.  OCR 또는 시각 추출이 완전하지 않으면 `partial` 또는 `uncertain`으로 표시하고, 본문에도 불확실 항목을 명시합니다.
10. Domain Log는 가능한 한 `extracted.md`와 `manifest.md`, 필요 시 원본 아티팩트 링크를 함께 남깁니다.
11. Dashboard는 raw 파일을 직접 소비하기보다 Status Note를 진입점으로 유지합니다.
12. 첨부파일을 찾지 못하면 `manifest.md`와 `extracted.md`에 missing attachment warning을 남깁니다.

### F. Finance 자산 관찰 기록 처리 상세 규칙
1.  **추출 항목**: 날짜, 총자산/투자자산/현금/부동산/부채/순자산, 변화량, 주요 종목 변동, 배당/이자/세금/건보료 신호, 환율 신호, 매수/매도 충동 및 실제 조치 필요 여부, Risk 여부, 회고용 요약.
2.  **출력 라우팅** (도메인 키 기준):
    *   `finance/<Emoji>_Finance_Log.md`에 관찰 기록 append.
    *   `finance/<Emoji>_Finance_Status.md` 최신 상태 갱신.
    *   `finance/Asset_Observation.md` 관련 지표 테이블(표) 업데이트.
    *   해당 주차 `weekly/YYYY-Www.md`의 투자/자산 섹션에 연계 기록 반영.
    *   해당 월 `monthly/YYYY-MM.md`의 투자/자산 섹션에 연계 기록 반영.
    *   `dashboard/life_dashboard.md`의 Finance Signals 갱신.
    *   필요 시 `dashboard/action_board.md` (작은 Actions) 및 `dashboard/risk_board.md` (Risks)에 등록.

### G. 파일 안전 규칙
*   `<inbox>/latest_md.md`에서 텍스트를 처리한 후, 분석이 완전히 끝나고 라우팅 대상 파일에 적용되기 전까지는 원본 메모 내용을 파괴하거나 삭제하지 마십시오.
*   처리 완료 후에는 원본 텍스트, 첨부파일, 추출본을 `<sources>/` Source Bundle로 이동/복사하여 안전하게 보관하십시오.
*   `<inbox>/latest_md.md`는 성공적으로 처리되면 비웁니다.
*   `<inbox>/raw/` 및 `<inbox>/attachments/`에는 처리 완료된 queue 파일이나 orphan 파일을 남기지 않습니다. 단, Source Bundle에 안전하게 보관되기 전에는 삭제/이동하지 않습니다.
*   `<inbox>/tmp/`는 임시 저장 예외이므로 자동 정리하지 않습니다.
*   **추적성 보장 (Traceability Link)**: 처리 완료 후, 해당 주차 주간 리뷰의 `## 수집 근거 및 원천 링크 (Raw References)` 섹션에 Source Bundle의 `source.md`, `extracted.md`, 필요 시 `manifest.md` 위키링크를 기입하여 결론의 근거를 보존해야 합니다.
*   월간 리뷰의 `## 주간 회고 링크 (Weekly References)`에는 연결된 주간 리뷰 목록을 반드시 기입합니다.
*   비텍스트 입력의 경우 `extracted.md`만 남기고 Original Artifact를 잃어버리면 **추적성 실패**로 간주합니다.
*   **Mermaid 문법 및 렌더링 무결성 검증**: 새로 생성하거나 수정한 모든 마크다운 파일 내의 Mermaid 다이어그램은 문법적 무결성을 자체 검증하여 렌더링 오류가 없음을 확실히 점검한 후 반영을 마무리하십시오.

### G-1. Obsidian Refresh Bridge 규칙

Harness의 파일 작업은 로컬 Markdown 파일시스템과 Git을 canonical source of truth로 사용합니다. Obsidian URI나 Advanced URI는 UI control bridge로만 사용합니다.

1. Source Bundle 생성, 첨부파일 이동/복사, 도메인 노트 생성/수정/삭제처럼 파일/폴더 목록이 바뀐 batch operation이 성공하면 마지막에 File Explorer refresh를 한 번만 실행할 수 있습니다.
2. 파일마다 refresh를 반복 실행하지 않습니다.
3. refresh 실패는 인박스 처리 실패로 간주하지 않습니다. 경고와 수동 fallback을 남기고 처리를 완료합니다.
4. URI bridge로 전체 Markdown 생성, YAML/frontmatter 수정, raw 파일 이동, batch note update를 수행하지 않습니다.
5. primary output note가 명확한 경우에만 선택적으로 해당 노트를 열 수 있습니다.

### H. 사용자 언어 및 README 동기화 규약 (User Language & README Sync Contract)
1.  **사용자 대면 한국어 기본 규칙**: 사용자가 읽는 모든 최종 답변, 분석 보고서, 새로 작성되는 Markdown 문서, 회고록 및 대시보드 요약 텍스트는 **자연스러운 한국어**로 작성되어야 합니다. 기술 용어(Source Bundle, frontmatter 등)나 파일명, 식별자, 코드 등은 표준 영어 표기를 유지합니다.
2.  **Structure Sync 의무**: 에이전트는 폴더 구조 변경, 새로운 도메인 추가, 소스 번들 메타데이터 키 변경, 또는 템플릿 변형 등 시스템 구조와 관련된 작업을 수행한 경우, 동일 작업 범위 내에서 `harness/contracts/structure_sync_contract.md`를 기준으로 README, AGENTS, config, contracts, prompts, templates, schemas, examples, tests를 함께 점검하고 업데이트해야 합니다.
3.  **README.md 단독 갱신 금지**: README는 최상위 매뉴얼이지만 단일 진실 공급원이 아닙니다. 구조 변경이 있으면 README와 실행 계약서/프롬프트가 같은 라우팅 규칙을 말해야 합니다.
