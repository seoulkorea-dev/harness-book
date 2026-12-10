# 공통 Guide 품질 보완 2차 및 영향 재검수 — 2026-12-11

- 원고 기준: eac9cdae10e5798ecb4682f7eeaf0afa6f5322e2
- 공통 Guide: ai-book guide-validation-20261210, d560bc158113be169528cca089750fa31ba23954.
- BOOK_SPEC 자체 및 Guide 개정 제외. 원고의 의미, 문장 연결, 기술 범위와 참조 정확성을 보완한다.

| ID | 위치 | 기준 | 확인 및 보완 |
|---|---|---|---|
| R2-01 | 1장 loop | W-010, Q-005, Q-008 | Stop 훅의 연속 재개 상한과 도구 호출 시 초기화 조건을 명시. 전체 작업 종료 보장과 구분. |
| R2-02 | 1장 loop | W-010, Q-005, Q-008 | 금지 및 확인 요청 규칙의 EndConversation 예외를 명시하여 9장 권한 모드 설명과 일치시킴. |
| R2-03 | 3장 practical-design | W-004, S-011 | 변경 승인 뒤 갱신 범위 지정의 중복 제거. 기존 파일, 설정, 검사 조건을 보존. |
| R2-04 | 7장 rubric/예제, 10장 criteria | Q-013, W-019 | ch03#files를 가리키는 두 참조 문구를 현재 실제 소제목과 일치시킴. 앵커 불변. |
| R2-05 | 7장 검증 기준 보호, 9장 isolation | S-009, Q-005, Q-008 | 셸 샌드박스와 전체 프로세스 격리의 범위를 구분. 기존 시험 설정과 제품별 책임 보존. |
| R2-06 | 9장 도입 | W-004 | 반복된 연결어 정리. 기존 소개 순서 유지. |

공식 근거 조회: 2026-12-11, https://code.claude.com/docs/en/hooks (Stop input), https://code.claude.com/docs/en/permission-modes (Available modes), https://code.claude.com/docs/en/sandboxing (What runs outside the sandbox, How sandboxing relates to permissions). 특정 버전의 실제 실행 검증은 아님.

수정 전후 원본과 웹 생성본 10개 HTML에서 figure, pre 및 id/href/data-ref/data-page-target 목록이 동일함을 확인했다. 원고의 기술적 의미와 승인된 구성의 보존을 우선한다. 새 빌드 및 렌더 결과는 해당 커밋의 Actions에서 확인한다. 실제 실행 및 출판 권리, 최종 합본 페이지 참조와 전체 의미/Gate 전수 판정은 별도 미확인이다. 기존 자동 검사 성공을 해당 미확인 범위의 합격 근거로 확대하지 않는다.
