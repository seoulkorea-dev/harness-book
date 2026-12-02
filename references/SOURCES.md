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
