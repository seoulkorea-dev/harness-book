# 그림 반영 검증 관문

- 기준 Guide commit: 93dc4a68e4837a367f7c0b2df44beefc5959cf32
- 변경 감지 기준: 60592c00e1b49663f0a13a373d92a304cda9272c. 기존 그림 전체의 통과 인증이 아닙니다. 그림 5-1은 명시적 미통과 대상으로 계속 검수합니다.
- 로컬 실행: `node docs/revision/figure-gate.mjs --self-test`, `node docs/revision/figure-gate.mjs`. Git 전체 이력 필요. 실제 변경 전후 figure HTML 해시를 출력합니다.
- 그림별 검수 기록: 실행 결과의 record 경로에 JSON을 작성합니다. 필드: guide_sha, source_sha256, web_sha256, author, reviewer, must (requirement, source, figure_label, status), checks (id, status, evidence, N/A일 때 reason). 36개 기준은 REVIEW_GUIDE 참조. 실제 SVG/웹/B5/흑백 렌더와 독자 평가 근거의 파일 위치/식별자를 evidence에 기록합니다. 가짜 근거와 허위 독자 평가 금지. N/A 허용 범위는 코드에 보수적으로 제한합니다.
- CI 및 Pages 빌드에서 실패 시 배포 차단. 기존 브랜치 보호 미설정이므로 원격 push 자체를 막지 못합니다. 필수 상태 검사 및 보호된 브랜치 설정은 저장소 관리자에게 남아 있습니다. 관리자 또는 직접 워크플로 수정의 우회 가능성도 있습니다.
- 자동 검증은 필드·상태·해시·변경 감지의 검증이며 사람 검수의 진위나 기술 의미를 자동 보증하지 않습니다. 기준 Guide가 바뀌면 검증 코드의 기준 SHA 갱신 및 재검수 필요. 기존 그림 삭제 또는 구조 변경은 별도 승인 후 기준점 이관 필요.
