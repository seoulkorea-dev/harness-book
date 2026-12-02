# 하네스 엔지니어링 — Guide

2026-12-02 승인 구조. **이 브랜치는 집필·검수·작업 기준과 세션 인수인계 전용이며 원고, 사이트, 빌드 도구, Workflow를 포함하지 않습니다.**

## 먼저 읽을 문서

| 문서 | 역할 |
|---|---|
| [BOOK_SPEC](standards/BOOK_SPEC.md) | 책의 목적, 독자, 현재 목차, 기술 범위, 출판 조건 |
| [BOOK_STANDARD](standards/BOOK_STANDARD.md) | 집필 및 편집 원칙, 문단 흐름, 표 |
| [STYLE](standards/STYLE.md) | 표현, 용어, 링크, 인용 |
| [FIGURE_STYLE](standards/FIGURE_STYLE.md) | 그림 제작 규격 |
| [REVIEW_RULES](standards/REVIEW_RULES.md) | 검수 및 판정 기준 |
| [GIT_OPERATION](standards/GIT_OPERATION.md) | 브랜치 운영과 Guide·Hand-off 관계 |
| [DECISIONS](history/DECISIONS.md) | 변경 이유와 결정 이력(실행 목록 아님) |
| [FAILURES](history/FAILURES.md) | 반복 오류와 재발 방지 |
| [SOURCES](references/SOURCES.md) | 원본 위치와 이관 범위·제한 |
| [그림 명세](references/templates/figure-spec.md) | 새 그림 제작 시 활용 |
| [Hand-off Template](hand-off/book-Hand-off-template.md) | 재사용할 인수인계 표준 |
| [Hand-off Current](hand-off/book-Hand-off-current.md) | 현재 세션의 작업 상태 및 To-Do |

## 우선순위와 작업 시작
1. 저자의 최신 명시 지시 → 이 Guide의 현행 확정 기준 → Hand-off Current의 진행 상태.
2. 신규 세션은 이 README와 해당 현행 기준, Current를 읽고 실제 revision HEAD 및 원고와 대조한다. Guide가 Hand-off보다 우선한다.
3. History는 왜 변경했는지 확인하는 용도다. 과거 지시를 현재 작업으로 재실행하지 않는다.
4. 변경된 기준은 Guide 원본 한 곳만 수정하고 History에 결정 이유를 기록한다. Hand-off에는 해당 링크와 현재 작업의 영향만 적는다.
5. To-Do는 Current에만 둔다. 완료 업무는 목록에서 제거한다. Template에는 특정 프로젝트의 상태를 넣지 않는다.

**공개 범위:** 이 저장소는 public입니다. guide는 빌드에서 분리되지만 비공개 브랜치는 아닙니다. 이 책의 공개 저장소 및 저자가 이번에 승인한 범위에서 확인한 기준만 관리하며, 과거 비공개 book-kit의 내용이나 비밀·인증 정보는 가져오지 않습니다.

원고: [main](https://github.com/seoulkorea-dev/harness-book/tree/main), [revision](https://github.com/seoulkorea-dev/harness-book/tree/book-revision-20261128). Guide는 원고 브랜치에 병합하지 않습니다.

자료 이관의 한계: 10월 28일 이전 기준이 book-kit으로 이관된 기록이 있으나 해당 저장소는 현재 연결에서 404입니다. 확인 가능한 과거 기준의 유효 항목, 최신 세션에서 확인한 결정, 실제 원고를 선별했습니다. 모든 과거 대화와 외부 book-kit 최신 원문을 확인했다고 주장하지 않습니다. 구체적인 근거와 제외 내역은 SOURCES를 참조합니다.
