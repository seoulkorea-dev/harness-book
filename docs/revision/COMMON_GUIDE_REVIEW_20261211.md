# 공통 Guide 기반 품질 보완 및 재검수 — 2026-12-11

- 기준 원고: 109c1c7d4fc8800d673f8393c753ab92351f2d6a
- 지정 공통 Guide: ai-book guide-validation-20261210, d560bc158113be169528cca089750fa31ba23954.
- 수행 범위: 이전 검수 지적에 따른 원고 수정 및 영향 재검수. BOOK_SPEC 자체의 갱신 및 정합성 검사는 제외한다. 132개 공통 규칙, 36개 그림 Gate 수는 변경하지 않는다.
- 승인된 장 제목, 정의, 질문, 예제 파일, 그림, 표, 코드, 디자인 및 출판 규격 보존. main 변경 없음.

| ID | 위치 | 기준 | 조치 및 현재 근거 |
|---|---|---|---|
| R-01 | ch03#practical-design | W-002, W-004 | 연속 두 문장의 사례 반복을 한 문장으로 정리. 원본/생성본 각각 1회 반영, 의미와 그림 보존. |
| R-02 | ch09#approval | W-004, W-010 | 승인 범위 설명의 반복 제거 및 검사 실행의 위험 조건 명시. 원본/생성본 각각 1회 반영. |
| R-03 | ch09#isolation | Q-005, Q-008, W-010 | 공식 문서에서 대부분의 확인 생략, deny/ask의 예외(EndConversation), 위험한 삭제의 설정별 확인 또는 거부, 격리 환경 권고를 대조. 기존 인용 ID 유지. 일반 설명은 보완했으나 제품별 실제 실행 시험은 미수행. |
| R-04 | ch08#logs | S-009, Q-008 | 모든 훅을 강제 수단으로 일반화한 문장을 통제 또는 기록의 용도로 구분. 기존 인용과 실행 사례 보존. |
| R-05 | 공통 Guide | W-016, Q-017 | REVIEW 및 OPS에 재발한 가운뎃점 5개를 별도 ai-book 커밋 d560bc1에서 수정. 규칙 변경 없음. |

공식 자료 조회 2026-12-11: https://code.claude.com/docs/en/permission-modes (Available modes, Actions no mode auto-approves, Skip all checks with bypassPermissions mode), https://code.claude.com/docs/en/sandboxing (What the sandbox restricts, platform support), https://code.claude.com/docs/en/hooks (event-specific hook behavior). 원문의 일반적인 설명 범위만 수정하고 특정 버전의 재현 결과로 표시하지 않는다.

검수 방법: 수정 전후 6개 HTML의 figure 블록, pre 블록 및 id/href/data-ref/data-page-target 속성 배열 일치 검증. 기존 번호 및 인용 보존. 원격 Actions에서 새 커밋의 원고/생성본 일치 및 실습 자동 검사와 변경 영향 출력 검수를 확인해야 한다. 빌드 실행 전 성공을 선언하지 않는다.

잔여 검수: 최종 합본의 용어 풀이 페이지 참조 154개, 제품 실습의 전체 재현, 권리 및 외부 원문, 전체 통독과 기술적 의미 및 그림 Gate A~D의 남은 판정. 기존 시험 PDF를 신규 변경 페이지의 검수 결과로 재사용하지 않는다. 특정 도구/검수 파일의 부재나 BOOK_SPEC의 불일치를 차단 사유로 추가하지 않는다.
