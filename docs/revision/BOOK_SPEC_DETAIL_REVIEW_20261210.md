# BOOK_SPEC 상세 검수 및 보완 근거 — 2026-12-10

## 기준 및 제한
- 입력 BOOK_SPEC v0.2: commit 3907e66591849763c6b2796e6ae8f06ae3e74143, blob ecd8c6233eb18302457d9d704089cc3abca2dc8f.
- 기준 원고는 해당 커밋의 src/chapters/ 및 부록. 공통 가이드 고정 기준 e04b13b731d98db5e28850942943d99dfb5997d6. 이번 작업은 명세 검수·보완에 한정한다.
- 99절의 제목·앵커는 보존하고 설명 책임을 구체화했다. 설명 책임은 검토 후보이며 모든 절의 내용 충족 여부를 판정한 것은 아니다.
- 신규 합격 기준 및 표기 변경은 저자 승인 전 후보이다. 원고, 제품 설정, 배포 워크플로 및 공통 가이드는 수정하지 않는다.

## 1. 명세의 구조
| 항목 | 수량 | 결과 |
|---|---:|---|
| 장 | 10 | 유지 |
| 절별 설명 책임 | 99 | 구체화, ID·제목·앵커 보존 |
| 필수 내용 ID | 52 | 유지, C-06 3개 기준 보완 |
| 장별 질문 | 30 | 기존 연결 유지 |
| 핵심 용어 | 13 | 위치와 구분 후보 보완 |

설명 책임의 주된 담당 위치는 1장 정의·개념, 2장 설정 구성, 3장 업무 명세와 설정 연결, 4장 요청, 5장 정보, 6장 위임, 7장 검증, 8장 기록·인계, 9장 위험, 10장 제품 비교다. 재설명은 해당 장의 적용 조건 또는 사례 이해에 필요한 범위로 제한한다. 99절의 기술적 상세 충족 여부, 중복 서술 유무 및 독서 흐름은 후속 검수 대상이다.

## 2. 개념 및 용어 대조
| ID | 위치 | 확인 내용 | 후속 처리 |
|---|---|---|---|
| DTL-01 | 시작하며, 1장 background | 모델 역할과 도구 정의가 2장 이전에 등장 | 최초 등장/정의/상세 위치 분리 |
| DTL-02 | 5장 kinds, 6장 도입 | 세션 설명은 6장 이전에 존재 | 최초 설명을 5장으로 기록 |
| DTL-03 | 9장 kinds, isolation | 격리 정의와 상세 설명의 위치가 다름 | 정의 위치 수정 |
| DTL-04 | 1장 agent-harness, site.json ch01 desc | 본문은 모델·하네스·도구의 대표 결합을 설명하나 메타데이터는 모델과 하네스로만 요약 | 도구는 하네스가 연결하는 기능이라는 관계를 유지하여 메타데이터 수정 여부 검토. 원고 미변경 |
| DTL-05 | 6장 multi-agent | 동일 모델 공유 및 별도 실행 단위, 고정 워크플로 구분이 본문에 명시됨 | 기술 범위와 C-06-M03에 반영 후보 |
| DTL-06 | 6장 split | 작업 단위 목록의 네 항목은 작업, 완료 기준, 확인 방법, 통과 값 | C-06-M02의 입력·범위·선행 조건은 업무 명세 및 작업 설명과 연결하도록 구체화 |
| DTL-07 | 6장 revision-application | 삭제된 함수 모의 코드가 아니라 위임 설계 양식 제공 | C-06-M05의 합격 조건을 설계 양식의 입력·권한·반환·판정 책임으로 명확화. 기존 승인 코드 삭제 보존 |

## 3. Reasoning / Inference 원어 대조
기준일 2026-12-10. 국문 표기 후보는 Reasoning=추론, Inference=모델 실행. 원어 그대로의 표기가 필요한 최초 설명은 병기한다. 모든 분야에 통용되는 번역이라고 단정하지 않고 이 책에서의 구분으로 사용한다.

| ID | 위치 | 현재 표현 | 원어 및 의미 판정 | 수정 후보 |
|---|---|---|---|---|
| R-01 | ch01#loop | 모델 추론과 도구 호출 | OpenAI 글의 inference 및 tool calling. 모델 호출을 통한 출력 생성 | 모델 실행과 도구 호출 |
| R-02 | ch01#meanings | 모델이 추론을 정리하고(생각) | ReAct의 reasoning traces. 판단 과정 | 추론 의미 유지, 앞 정의와 연결 |
| R-03 | ch01#manager | 모델의 추론 능력 | 문맥상 문제 해결을 위한 판단 역량 | 추론 의미 유지 |
| R-04 | ch05#retrieval | 모델이 추론하기 전에 | Anthropic 글의 pre-inference time retrieval | 모델을 실행하기 전에 |
| R-05 | ch01#background 및 appendix/terms | 두 개념의 명시적 구분 항목 없음 | 정의 추가 필요 | 모델 실행은 학습된 모델에 입력을 주고 출력을 생성하는 계산 과정, 추론은 정보를 바탕으로 판단을 도출하는 과정으로 구분. 모델 실행 중 추론이 수행될 수 있음. |

참조 원문:
- OpenAI, Unrolling the Codex agent loop — https://openai.com/index/unrolling-the-codex-agent-loop/ (inference와 tool calling의 반복)
- Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models — https://arxiv.org/abs/2210.03629 (reasoning과 action의 교차)
- Anthropic, Effective context engineering for AI agents — https://www.anthropic.com/research/effective-context-engineering-for-ai-agents (pre-inference retrieval)
위 자료는 해당 표현을 확인하기 위한 출처이며 제품 동작 전수 검증, 저작권 최종 판정은 아니다.

## 4. 검수 상태
- P-006: 위치와 개념 구분을 보완했으나 국문 표기 승인 및 원고 반영 전 UNVERIFIED.
- P-008/009/010/011: 설명 책임·연결 후보를 구체화했으나 독서 흐름 및 필수 내용 충족 전수 검수 전 UNVERIFIED.
- P-005/012/013/014: 제품 최신성·개별 시각화 목적 및 권리·제작 규격·개정 영향 등 전수 검수 미완료.
- P-015: 기획 전체 합격 아님. 필수 미확인·미승인 상태를 유지한다.
- 이전 v0.2의 push Actions가 success인 것을 확인했다. 현재 변경의 CI 및 웹/B5 출력 판정과 구분한다.
