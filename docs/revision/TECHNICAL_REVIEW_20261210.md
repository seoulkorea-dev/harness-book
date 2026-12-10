# 기술 정합성 추가 검수 및 수정 — 2026-12-10

기준: ddd5bd8501670e483c4f2f831a04aa581fc5dfa1. 자체 검수. 저자 요청에 따라 확인된 오류 수정과 후속 검수를 병행한다. 승인 범위 외 변경 없음.

| ID | 규칙 | 대상 | 근거 및 교정 | 재검수 |
|---|---|---|---|---|
| T-01 | Q-005/Q-008/W-013 | 1장 loop, 3장 종료 조건, 8장 실행 로그, 부록 Turn | Agent SDK 공식 문서 How the agent loop works, Turns and messages (https://code.claude.com/docs/en/agent-sdk/agent-loop, 2026-12-10): 도구 호출이 포함된 각 턴 및 마지막 텍스트 응답 턴을 모두 센다. 기존 도구 왕복 횟수만 세는 설명 수정. 한 턴에 여러 도구 호출이 있을 수 있음. | 4개 원본 및 생성본 일치, 기존 인용 및 ID 유지; 실제 SDK 실행 미확인 |
| T-02 | S-009/Q-008 | 1장 loop | 상한 도달과 상한에 따른 미완료 중단을 구분. 공식 문서의 error_max_turns와 정상 최종 응답 관계를 반영. | 문맥 자체 검수 |
| T-03 | Q-005 | 9/10장 권한 모드 | 공식 문서 Choose a permission mode (https://code.claude.com/docs/en/permission-modes, 2026-12-10)에서 명시한 deny/ask 및 별도 보호 조건이 유지됨을 확인. EndConversation 등 문서상 예외와 실행 버전별 조건은 추가 대조 대상. | 기존 일반 설명 유지, 완전 합격 아님 |
| T-04 | Q-005 | 10장 Codex | Agent approvals & security (https://developers.openai.com/codex/agent-approvals-security, 2026-12-10)에서 로컬 sandbox와 approval의 분리, Auto의 workspace-write/on-request 예시 확인. 본 장에 폐기된 untrusted approval_policy 설정 없음. | 정책 일부 대조; 실행 및 전체 설정/규칙 미검증 |

직전 ddd5bd8: Pages 및 렌더 Actions 성공. 브라우저 B5 검토용 338쪽, 번호 표 67개, SVG 23개(번호 그림 22), SVG 텍스트 경계/겹침/헤더 침범, 표 폭 경고 각각 0건. 문장 시작부 줄바꿈 후보 232건은 오류 확정값이 아니다. 최종 인쇄 조판과 시각 전수 판정 별도.

기존 6개 Guide 및 BOOK_SPEC, 모든 표·그림·코드, 장·절 번호 보존. 신규 CI 및 배포 확인 별도. 출처/권리와 제품 실습의 미확인 상태는 UNVERIFIED_LIST 및 이전 기록대로 유지. main 병합 금지.
