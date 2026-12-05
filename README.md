# 하네스 엔지니어링 — Guide

2026-12-02 승인 구조. **이 브랜치는 집필·검수·작업 기준과 세션 인수인계 전용이며 원고, 사이트, 빌드 도구, Workflow를 포함하지 않습니다.**

## 공식 가이드 (6개)

| 순서 | 파일 | 국문 가이드명 | 핵심 역할 |
|---:|---|---|---|
| 1 | [PLAN_GUIDE.md](standards/PLAN_GUIDE.md) | 도서 기획 가이드 | 기획·범위·목차 |
| 2 | [STRUCTURE_GUIDE.md](standards/STRUCTURE_GUIDE.md) | 구성·집필 가이드 | 장·절 구조·표 설계 |
| 3 | [WRITING_GUIDE.md](standards/WRITING_GUIDE.md) | 문체·표기 가이드 | 문장·용어·인용 |
| 4 | [FIGURE_GUIDE.md](standards/FIGURE_GUIDE.md) | 그림·도표 가이드 | 도표·색상·SVG, v2.6 제작 절차 |
| 5 | [REVIEW_GUIDE.md](standards/REVIEW_GUIDE.md) | 원고 검수 가이드 | R1~R19 및 그림 검수 36개 항목 |
| 6 | [OPS_GUIDE.md](standards/OPS_GUIDE.md) | 작업·Git 운영 가이드 | Git·세션 인수인계 |

그림 제작은 FIGURE_GUIDE, 그림 검수는 REVIEW_GUIDE에서 시작합니다. 실제 디자인 수치는 FIGURE_GUIDE를 원본으로 관리하며 REVIEW_GUIDE는 검사 방법과 판정을 관리합니다.

## 보조 문서 (현행 독립 가이드 아님)

출처·결정·실패의 이력 링크는 삭제 전 기준 커밋에 고정했습니다. 원본은 Git 이력에 보존됩니다. 현재 별도 파일은 남겨 두며 최종 삭제 여부는 저자가 결정합니다.

| 파일 | 역할 |
|---|---|
| [SOURCES](https://github.com/seoulkorea-dev/harness-book/blob/09af00c955ad1401bcb5669b7aa604b1884a22c4/references/SOURCES.md) | 출처 및 이관 추적 |
| [그림 명세](standards/FIGURE_GUIDE.md) | FIGURE_GUIDE 12절 내장 양식; 별도 파일은 역사적 참조 |
| [v2.6 원문](references/templates/illustration-workflow-v2.6.md) | 역사적 원본, 제작/검수 기준은 공식 가이드에 통합 |
| [DECISIONS](https://github.com/seoulkorea-dev/harness-book/blob/09af00c955ad1401bcb5669b7aa604b1884a22c4/history/DECISIONS.md) | 변경 이유 및 승인 이력 |
| [FAILURES](https://github.com/seoulkorea-dev/harness-book/blob/09af00c955ad1401bcb5669b7aa604b1884a22c4/history/FAILURES.md) | 과거 오류와 재발 방지 근거 |
| [Hand-off Template](hand-off/book-Hand-off-template.md) | 인수인계 양식 |
| [Hand-off Current](hand-off/book-Hand-off-current.md) | 현재 상태 및 To-Do |

## 우선순위와 작업 시작
1. 저자의 최신 명시 지시 → 이 Guide의 현행 확정 기준 → Hand-off Current의 진행 상태.
2. 신규 세션은 이 README와 해당 현행 기준, Current를 읽고 실제 revision HEAD 및 원고와 대조한다. Guide가 Hand-off보다 우선한다.
3. History는 왜 변경했는지 확인하는 용도다. 과거 지시를 현재 작업으로 재실행하지 않는다.
4. 변경된 기준은 Guide 원본 한 곳만 수정하고 결정 이유와 승인 근거는 Git 커밋 및 유지하는 History에 기록한다. Hand-off에는 해당 링크와 현재 작업의 영향만 적는다.
5. To-Do는 Current에만 둔다. 완료 업무는 목록에서 제거한다. Template에는 특정 프로젝트의 상태를 넣지 않는다.

**공개 범위:** 이 저장소는 public입니다. guide는 빌드에서 분리되지만 비공개 브랜치는 아닙니다. 이 책의 공개 저장소 및 저자가 이번에 승인한 범위에서 확인한 기준만 관리하며, 과거 비공개 book-kit의 내용이나 비밀·인증 정보는 가져오지 않습니다.

원고: [main](https://github.com/seoulkorea-dev/harness-book/tree/main), [revision](https://github.com/seoulkorea-dev/harness-book/tree/book-revision-20261128). Guide는 원고 브랜치에 병합하지 않습니다.

자료 이관의 한계: 10월 28일 이전 기준이 book-kit으로 이관된 기록이 있으나 해당 저장소는 현재 연결에서 404입니다. 확인 가능한 과거 기준의 유효 항목, 최신 세션에서 확인한 결정, 실제 원고를 선별했습니다. 모든 과거 대화와 외부 book-kit 최신 원문을 확인했다고 주장하지 않습니다. 구체적인 근거와 제외 내역은 SOURCES를 참조합니다.
