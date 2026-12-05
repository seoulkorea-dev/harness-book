# 자료 위치와 선별 이관 근거

## 현행 원고
- [main](https://github.com/seoulkorea-dev/harness-book/tree/main): 출판 확정본. 확인 HEAD 5cc428b5fae752fa237be904fb800c77ccf8f1a1.
- [revision](https://github.com/seoulkorea-dev/harness-book/tree/book-revision-20261128): 개정 원고. 확인 HEAD e88d66499fcb42d32080cdce1733a01ba1210a05.
- [개정 웹](https://seoulkorea-dev.github.io/harness-book/revision/) 및 [브랜치 비교](https://github.com/seoulkorea-dev/harness-book/compare/main...book-revision-20261128).
- 원본: src/index.html, src/chapters/prologue.html, ch01.html~ch10.html, epilogue.html, src/appendix/terms.html, practice.html. 생성본: index.html, chapters/, appendix/, assets/, examples/. appendix/references.html은 현재 배포 workflow에서 검사하는 생성본 경로입니다. src/appendix/references.html 조회 실패를 다른 경로로 추정하지 않습니다.
- Workflow: .github/workflows/pages-revision.yml(개정 브랜치 push/수동), render-review.yml(개정 브랜치 지정 원고·디자인 경로 변경/수동). guide는 해당 트리 및 경로에 포함하지 않습니다.

## 역사적 기준 원본(현행 Guide가 우선)
- [docs-inventory의 트리](https://github.com/seoulkorea-dev/harness-book/tree/50a9b7d1647a54415e37302faabede0a31356c56): 과거 11장 원고와 기준이 함께 있던 커밋. 현재 원고로 사용하지 않습니다.
- [BOOK_STANDARD](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/BOOK_STANDARD.md), [STYLE](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/STYLE.md), [FIGURE_STYLE](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/FIGURE_STYLE.md), [REVIEW_RULES](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/REVIEW_RULES.md), [AUTHOR_PREFS](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/AUTHOR_PREFS.md), [BOOK_SPEC](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/BOOK_SPEC.md), [FAILURES](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/FAILURES.md).
- [10/27 플레이북](https://github.com/seoulkorea-dev/harness-book/blob/0e1d8086967bcfdec02bb33f0420af8d6c98ad7d/NEW_BOOK_PLAYBOOK.md): 흐름·문체 등 선별 근거. [후속 결정 D-144~149](https://github.com/seoulkorea-dev/harness-book/blob/b4189f32b0350ee8b4d702138d5c73b253828e8e/DECISIONS.md). [10/28 이전 기록](https://github.com/seoulkorea-dev/harness-book/commit/489d956c5eed47bf954cf26a5ba63be3d67d1eb5).
- book-kit: D-147/149/152에서 ../book-kit/book/PLAYBOOK.md 등으로 기준을 이전한 기록 확인. seoulkorea-dev/book-kit 조회는 404. kit-copies-untracked의 D-151에 비공개 저장소라는 기록이 있습니다. 현재 연결에서 해당 원문을 조회하지 못했습니다. 현행 문서가 해당 저장소의 최신 원문 전체를 복제·검증한 것은 아닙니다.
- [D-150 작가 검수 규칙](https://github.com/seoulkorea-dev/harness-book/blob/375e44bf41c2933641c4614315feb1dec1da4d44/DECISIONS.md), [별도 D-150/D-151 운영 기록](https://github.com/seoulkorea-dev/harness-book/blob/205485e030e9539d804929a80d3c35ddb326d3d3/DECISIONS.md). 번호가 중복되므로 각각의 커밋으로 구별합니다. 유효한 편집 규칙만 반영하고 과거 운영 도구 및 비공개 book-kit 원문은 이관하지 않습니다.
- 11/28 검수 인수인계 통합 v1.1, 11/29 Git 작업 방식 결정사항, 12/02 book-Hand-off.md v2.0을 기존 대화/자료에서 확인했습니다. 세 세션의 전체 전사본·승인 표지 파일·일부 수정안 원문은 미확보입니다.

## 선별 결과
| 이전 자료 | 처리 |
|---|---|
| BOOK_STANDARD, BOOK_SPEC, STYLE, AUTHOR_PREFS | 유효 규칙을 현행 BOOK_STANDARD, BOOK_SPEC, STYLE로 선별 통합 |
| FIGURE_STYLE, 그림 명세 | 최신 저자 수정 기준을 적용해 현행화 |
| REVIEW_RULES | 유효 검수 규칙을 보존하고 과거 자동화·에이전트 의무 제거 |
| DECISIONS, FAILURES | 현재 적용에 필요한 주요 결정 및 재발 방지 기록만 선별 |
| NEW_BOOK_PLAYBOOK | 유효 문단 흐름 원칙을 통합. 과거 플레이북 전체 복사 금지 |
| AI_DIAGRAM_GUIDE, diagram_guide | 중복 및 구형 시각 스타일은 이전하지 않음. 필요한 규격은 FIGURE_STYLE 원본으로 통합 |
| 기존 HANDOFF, DASHBOARD, AUTHOR_QUEUE, 과거 보고 및 PR 리뷰 | 완료 업무·구형 작업 절차 이전하지 않음. 현재 진행 사항만 Current |
| HARNESS_SETUP, RUNBOOK, CLAUDE.md, .claude, lint, tools | 과거 실행 환경. 새 guide에 복사하지 않음 |
| 구형 원고, HTML, 그림 자산, 연구·실습 파일, 사이트 및 Workflow | Guide로 이전하지 않음. 원고는 main/revision에서 관리 |
| 과거 장별 명세 및 예제 사실 | 현재 원고·코드 기준으로 확인. 오래된 명세를 신규 작업 지시로 사용하지 않음 |

원본 링크는 브랜치가 아니라 확인한 커밋에 고정했습니다. 별도 원고 복사본을 guide에 두지 않습니다.


## 2026-12-05 통합 출처 및 이관 추적

- 통합 전 14개 파일의 원본은 [기준 커밋 36c9ba5](https://github.com/seoulkorea-dev/harness-book/tree/36c9ba55f5626844091bbf6e179d6cbe5c31fe15)에 보존됩니다. 역사적 원본의 절 이름·링크는 해당 SHA로 확인합니다. 현행 가이드만 실행 기준입니다.

| 원본/영역 | 현행 위치 | 처리 |
|---|---|---|
| BOOK_SPEC.md | [PLAN_GUIDE](../standards/PLAN_GUIDE.md) | 기존 유효 본문 보존 및 역할 정리 |
| BOOK_STANDARD.md | [STRUCTURE_GUIDE](../standards/STRUCTURE_GUIDE.md) | 기존 유효 본문 보존 및 역할 정리 |
| STYLE.md | [WRITING_GUIDE](../standards/WRITING_GUIDE.md) | 기존 유효 본문 보존 및 역할 정리 |
| FIGURE_STYLE.md | [FIGURE_GUIDE](../standards/FIGURE_GUIDE.md) | 기존 유효 본문 보존 및 역할 정리 |
| REVIEW_RULES.md | [REVIEW_GUIDE](../standards/REVIEW_GUIDE.md) | 기존 유효 본문 보존 및 역할 정리 |
| GIT_OPERATION.md | [OPS_GUIDE](../standards/OPS_GUIDE.md) | 기존 유효 본문 보존 및 역할 정리 |
| v2.6 0절·Step 1~8 | FIGURE_GUIDE 10절 | 원고 의미/필수 정보/경계/책임/시점/추적/배치 전문 이관 |
| v2.6 2.1~2.4 | FIGURE_GUIDE 11절 | 배치 적용 조건·시각 위계·SVG 규격 이관, 구형 1200폭/팔레트/아이콘은 최신 도서 디자인으로 대체 |
| v2.6 Gate A01~A12, B01~B12, C01~C06, D01~D06 | REVIEW_GUIDE | 36개 ID 및 원문 판정 조건 보존 |
| v2.6 4절·회귀 시험·판정 상태 | REVIEW_GUIDE | 재현성, 실패 판정, 출판 완료 조건 보존 |
| v2.6 5절 및 figure-spec | FIGURE_GUIDE 12절 / REVIEW_GUIDE 검수 결과 / figure-spec 양식 | 제작·검수 산출물 분리 |
| BOOK_STANDARD 그림 캡션 색상 | FIGURE_GUIDE 11절 | 그림 캡션 색 이관, 표 캡션 규격은 STRUCTURE_GUIDE 유지 |
| Hand-off Current 3.1~3.4 | FIGURE_GUIDE / REVIEW_GUIDE / OPS_GUIDE | 지속 규칙 이관, 현재 상태와 기준 참조만 Current에 유지; 기존 기록은 기준 커밋 보존 |
| DECISIONS 및 FAILURES | 관련 Guide / REVIEW_GUIDE E01~E33 | 최신 승인 기준 및 예방 검사 반영, 과거 기록 보존 |
| 과거 AI_DIAGRAM_GUIDE.md, diagram_guide.md, AUTHOR_PREFS.md | FIGURE_GUIDE 11절 / REVIEW_GUIDE | 직접 원문 재조회. 구조·경계·인쇄·독해·흐름 등 유효 취지 반영. 이전 색·아이콘·3D·텍스트 윤곽선·800px 틀·구형 에이전트와 도구 의무는 대체/폐기. diagram_guide 원본 6·7절은 내용 없음. |
| README 및 Hand-off Template | README / OPS_GUIDE / 양식 | 공식 6개 이름 및 참조 갱신 |

과거 원본: [AI_DIAGRAM_GUIDE](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/AI_DIAGRAM_GUIDE.md), [diagram_guide](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/diagram_guide.md), [AUTHOR_PREFS](https://github.com/seoulkorea-dev/harness-book/blob/50a9b7d1647a54415e37302faabede0a31356c56/AUTHOR_PREFS.md). 접근 불가 book-kit 및 미회수 과거 자료는 완전 이관을 주장하지 않습니다.

### 통합 후 재확인 (2026-12-05)
- 기존 6개 기준 파일의 목록·표 행을 신규 가이드 전체와 대조: 개별 문구 차이는 명칭·링크, 캡션 분리, 10-1 범례 보강 및 이에 따른 검수 참조 변경. v2.6 0절~8단계의 실질 문구는 일반 디자인 기본값 대체 외 동일, 36개 게이트 행 원문 동일. 별도 명세 파일 없이 제작할 수 있도록 FIGURE_GUIDE 12절에 양식을 내장. 단, 모든 과거 자료의 개별 규칙 완전성 및 독립 세션 재현성 검증은 아직 완료되지 않음. 보조 파일은 고유 이력·출처 및 운영 참조 검증 전 삭제하지 않음.

## 2026-12-05 후속 참조 정리
- 그림 명세 양식은 FIGURE_GUIDE 12절에 내장되어 별도 figure-spec 파일에 대한 제작 의존성을 제거했습니다. README는 출처·결정·실패 이력을 삭제 전 09af00c 기준 커밋으로 고정해 참조 경로를 보존합니다. 이 문서와 보조 파일은 저자가 직접 정리하기 전까지 유지합니다. 이전 외부 자료 및 독립 재현 시험 미확인 상태는 유지합니다.
