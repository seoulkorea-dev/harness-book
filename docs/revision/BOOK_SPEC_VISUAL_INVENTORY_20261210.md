# BOOK_SPEC 시각화 대상 목록 — 2026-12-10

기준 원고: 15e924160f6bf32149d1a663acd537391442a4a5. 본문 10개 장 및 시작하며의 번호가 붙은 표 70개, 그림 22개를 대상으로 한다. BOOK_SPEC 8절 E-10의 개별 항목 식별을 지원하는 검토 후보 목록이다. 캡션은 원고에서 추출하였으며 개별 교육적 목적, 필수 전달 정보, 출처·이용 권리, 렌더 검증은 별도 판정해야 한다. 이 목록만으로 필수 여부 및 품질 합격을 확정하지 않는다.

- 표: STRUCTURE_GUIDE 및 WRITING_GUIDE 참조. 열·행·정렬·단위, 본문과 코드 대응 확인.
- 그림: FIGURE_GUIDE 참조. 전달 정보, 연결 관계, 라벨, 읽기 순서, 크기 및 웹/B5 렌더 확인.
- 출처·권리: 개별 원본, 작성 경위, 공식 자료와의 관계를 COPYRIGHT_REVIEW.md, EXTERNAL_SOURCE_LIST.md 및 UNVERIFIED_LIST.md와 연결. 이 목록에서 개별 권리 판정을 수행하지 않았다.
- 아래 캡션은 제목과 캡션 내부 부연 문구를 함께 추출했을 수 있다.

| 항목 ID | 종류·번호 | 원고 / 절 앵커 | 캡션 (원고) | 개별 목적·권리·검증 |
|---|---|---|---|---|
| E-F00-01 | 그림 0-1 | [prologue.html / order](../../src/chapters/prologue.html#order) | 장 묶음의 순서와 제품 도입 경로 기본 설계부터 읽을 때와 제품을 도입할 때 읽는 순서가 다름 | UNVERIFIED |
| E-T01-01 | 표 1-1 | [ch01.html / background](../../src/chapters/ch01.html#background) | 모델만 호출할 때와 하네스 안에서 일할 때의 차이 | UNVERIFIED |
| E-F01-01 | 그림 1-1 | [ch01.html / agent-harness](../../src/chapters/ch01.html#agent-harness) | 에이전트의 대표 구현과 외부 실행 환경 모델이 요청한 실행은 하네스가 제공한 도구를 거쳐 외부 실행 환경에 작용함 | UNVERIFIED |
| E-F01-02 | 그림 1-2 | [ch01.html / loop](../../src/chapters/ch01.html#loop) | 에이전트 루프의 작동 흐름 검증 미달 시 재시도하는 구성의 예이며, 실행 한도와 종료 조건은 별도로 적용 | UNVERIFIED |
| E-T01-02 | 표 1-2 | [ch01.html / loop](../../src/chapters/ch01.html#loop) | 그림 1-2의 단계별 제약 | UNVERIFIED |
| E-T01-03 | 표 1-3 | [ch01.html / meanings](../../src/chapters/ch01.html#meanings) | 모델과 도구를 사용하는 세 가지 형태 | UNVERIFIED |
| E-T01-04 | 표 1-4 | [ch01.html / meanings](../../src/chapters/ch01.html#meanings) | 하네스라는 명칭의 쓰임 | UNVERIFIED |
| E-T01-05 | 표 1-5 | [ch01.html / layers](../../src/chapters/ch01.html#layers) | 모델과 세 설계 층의 제어 주체 | UNVERIFIED |
| E-T01-06 | 표 1-6 | [ch01.html / software-engineering](../../src/chapters/ch01.html#software-engineering) | 소프트웨어 엔지니어링 활동과 하네스 설계 | UNVERIFIED |
| E-T01-07 | 표 1-7 | [ch01.html / manager](../../src/chapters/ch01.html#manager) | 증상별 원인 층 | UNVERIFIED |
| E-T01-08 | 표 1-8 | [ch01.html / check](../../src/chapters/ch01.html#check) | 하네스의 일을 확인하는 위치 | UNVERIFIED |
| E-F01-03 | 그림 1-3 | [ch01.html / compare-runs](../../src/chapters/ch01.html#compare-runs) | 모델의 행동 선택과 하네스의 실행 제어 | UNVERIFIED |
| E-T01-09 | 표 1-9 | [ch01.html / compare-runs](../../src/chapters/ch01.html#compare-runs) | 루프의 종료 상태와 설계 의미 | UNVERIFIED |
| E-T02-01 | 표 2-1 | [ch02.html / 도입](../../src/chapters/ch02.html) | 하네스의 다섯 구성 요소와 누락 시 발생 문제 | UNVERIFIED |
| E-T02-02 | 표 2-2 | [ch02.html / permissions](../../src/chapters/ch02.html#permissions) | 가용성과 권한 평가의 차이 | UNVERIFIED |
| E-F02-01 | 그림 2-1 | [ch02.html / permissions](../../src/chapters/ch02.html#permissions) | 도구 가용성과 실행 권한의 흐름 거부도 결과로 이력에 남아 다음 판단에 쓰임 | UNVERIFIED |
| E-T02-03 | 표 2-3 | [ch02.html / permissions](../../src/chapters/ch02.html#permissions) | 권한 규칙과 권한 모드에 따른 처리 결과 | UNVERIFIED |
| E-F02-02 | 그림 2-2 | [ch02.html / components](../../src/chapters/ch02.html#components) | 하네스의 다섯 구성 요소와 모델의 판단 역할과 기록은 판단 보조, 도구 연결은 실행 지원, 권한과 검증은 실행 통제에 주로 기여함 | UNVERIFIED |
| E-T02-04 | 표 2-4 | [ch02.html / example](../../src/chapters/ch02.html#example) | 변경 요청 사항의 구성 요소별 결정 사항 | UNVERIFIED |
| E-T02-05 | 표 2-5 | [ch02.html / check](../../src/chapters/ch02.html#check) | 구성 요소별 확인 방법 | UNVERIFIED |
| E-T02-06 | 표 2-6 | [ch02.html / revision-application](../../src/chapters/ch02.html#revision-application) | 도구 실행 조건의 판정 위치 | UNVERIFIED |
| E-T02-07 | 표 2-7 | [ch02.html / publishing-case](../../src/chapters/ch02.html#publishing-case) | 집필 과정에서 반복된 실패를 예방하는 장치 | UNVERIFIED |
| E-T03-01 | 표 3-1 | [ch03.html / specification](../../src/chapters/ch03.html#specification) | 에이전트 명세서의 업무 항목 | UNVERIFIED |
| E-T03-02 | 표 3-2 | [ch03.html / specification](../../src/chapters/ch03.html#specification) | 명세서 항목별로 옮길 파일 | UNVERIFIED |
| E-T03-03 | 표 3-3 | [ch03.html / work-design](../../src/chapters/ch03.html#work-design) | 변경 요청 사항 구현 에이전트의 다섯 구성 요소 | UNVERIFIED |
| E-T03-04 | 표 3-4 | [ch03.html / work-design](../../src/chapters/ch03.html#work-design) | 변경 요청 사항 구현 에이전트의 업무 항목 | UNVERIFIED |
| E-F03-01 | 그림 3-1 | [ch03.html / work-design](../../src/chapters/ch03.html#work-design) | 구현 에이전트의 수정 범위와 작업 단위 완료 판정 흐름 작업 단위마다 완료 판정 주체와 통과 값의 변경 시점이 다르며, commit은 승인자가 확정함 | UNVERIFIED |
| E-T03-05 | 표 3-5 | [ch03.html / check](../../src/chapters/ch03.html#check) | 변경 요청 사항 구현 에이전트의 확인 방법 | UNVERIFIED |
| E-T03-06 | 표 3-6 | [ch03.html / practical-design](../../src/chapters/ch03.html#practical-design) | 명세 항목과 예제 코드의 대응 | UNVERIFIED |
| E-F03-02 | 그림 3-2 | [ch03.html / practical-design](../../src/chapters/ch03.html#practical-design) | 집필 작업의 하네스 구성 사례 | UNVERIFIED |
| E-F03-03 | 그림 3-3 | [ch03.html / practical-design](../../src/chapters/ch03.html#practical-design) | 하네스 개선 순서 | UNVERIFIED |
| E-T04-01 | 표 4-1 | [ch04.html / elements](../../src/chapters/ch04.html#elements) | 요청의 네 요소 | UNVERIFIED |
| E-F04-01 | 그림 4-1 | [ch04.html / elements](../../src/chapters/ch04.html#elements) | 요청의 네 요소와 결과 확인 | UNVERIFIED |
| E-T04-02 | 표 4-2 | [ch04.html / techniques](../../src/chapters/ch04.html#techniques) | 여섯 방법의 업무 요청 적용 예 | UNVERIFIED |
| E-T04-03 | 표 4-3 | [ch04.html / techniques](../../src/chapters/ch04.html#techniques) | 여섯 방법의 한계 | UNVERIFIED |
| E-T04-04 | 표 4-4 | [ch04.html / check](../../src/chapters/ch04.html#check) | 변경 요청 사항의 영향 검토 결과 확인 방법 | UNVERIFIED |
| E-F05-01 | 그림 5-1 | [ch05.html / kinds](../../src/chapters/ch05.html#kinds) | 정보의 종류와 컨텍스트에 들어가는 시점 | UNVERIFIED |
| E-T05-01 | 표 5-1 | [ch05.html / kinds](../../src/chapters/ch05.html#kinds) | 정보의 종류별 대표 자료와 관리 방식 | UNVERIFIED |
| E-T05-02 | 표 5-2 | [ch05.html / kinds](../../src/chapters/ch05.html#kinds) | 정보 제공의 구성 요소와 제약 | UNVERIFIED |
| E-F05-02 | 그림 5-2 | [ch05.html / retrieval](../../src/chapters/ch05.html#retrieval) | 정보를 제공하는 시점과 긴 작업의 기법 | UNVERIFIED |
| E-T05-03 | 표 5-3 | [ch05.html / retrieval](../../src/chapters/ch05.html#retrieval) | 그림 5-2의 구성 요소 | UNVERIFIED |
| E-T05-04 | 표 5-4 | [ch05.html / retrieval](../../src/chapters/ch05.html#retrieval) | 긴 작업의 컨텍스트 관리 기법 | UNVERIFIED |
| E-T05-05 | 표 5-5 | [ch05.html / example](../../src/chapters/ch05.html#example) | 변경 요청 사항을 구현하는 에이전트가 읽는 정보 | UNVERIFIED |
| E-T05-06 | 표 5-6 | [ch05.html / fail](../../src/chapters/ch05.html#fail) | 에이전트가 읽는 정보에서 생길 수 있는 실패를 예방하는 장치 | UNVERIFIED |
| E-T05-07 | 표 5-7 | [ch05.html / check](../../src/chapters/ch05.html#check) | 에이전트가 읽는 정보의 확인 방법 | UNVERIFIED |
| E-T05-08 | 표 5-8 | [ch05.html / revision-application](../../src/chapters/ch05.html#revision-application) | 컨텍스트 전달 범위의 선택 | UNVERIFIED |
| E-T06-01 | 표 6-1 | [ch06.html / selection](../../src/chapters/ch06.html#selection) | 맡길 업무의 선정 기준 | UNVERIFIED |
| E-F06-01 | 그림 6-1 | [ch06.html / split](../../src/chapters/ch06.html#split) | 작업 단위 목록과 처리 순서 | UNVERIFIED |
| E-T06-02 | 표 6-2 | [ch06.html / split](../../src/chapters/ch06.html#split) | 그림 6-1의 구성 요소 | UNVERIFIED |
| E-F06-02 | 그림 6-2 | [ch06.html / multi-agent](../../src/chapters/ch06.html#multi-agent) | 하위 에이전트에 나눠 맡기기 | UNVERIFIED |
| E-T06-03 | 표 6-3 | [ch06.html / multi-agent](../../src/chapters/ch06.html#multi-agent) | 그림 6-2의 구성 요소 | UNVERIFIED |
| E-T06-04 | 표 6-4 | [ch06.html / example](../../src/chapters/ch06.html#example) | 변경 요청 사항의 작업 단위 | UNVERIFIED |
| E-T06-05 | 표 6-5 | [ch06.html / fail](../../src/chapters/ch06.html#fail) | 변경 요청 사항을 나눌 때 생길 수 있는 실패를 예방하는 장치 | UNVERIFIED |
| E-T06-06 | 표 6-6 | [ch06.html / check](../../src/chapters/ch06.html#check) | 작업 단위의 확인 방법 | UNVERIFIED |
| E-T06-07 | 표 6-7 | [ch06.html / revision-application](../../src/chapters/ch06.html#revision-application) | 에이전트 실행 패턴의 선택 | UNVERIFIED |
| E-F06-03 | 그림 6-3 | [ch06.html / revision-application](../../src/chapters/ch06.html#revision-application) | 조율자와 역할별 작업자의 위임 구조 | UNVERIFIED |
| E-T07-01 | 표 7-1 | [ch07.html / criteria](../../src/chapters/ch07.html#criteria) | 완료 기준의 변환 예 | UNVERIFIED |
| E-F07-01 | 그림 7-1 | [ch07.html / methods](../../src/chapters/ch07.html#methods) | 완료를 판정하는 구조 | UNVERIFIED |
| E-T07-02 | 표 7-2 | [ch07.html / methods](../../src/chapters/ch07.html#methods) | 그림 7-1의 구성 요소 | UNVERIFIED |
| E-T07-03 | 표 7-3 | [ch07.html / methods](../../src/chapters/ch07.html#methods) | 검증 방법별 적용 대상 | UNVERIFIED |
| E-T07-04 | 표 7-4 | [ch07.html / rubric](../../src/chapters/ch07.html#rubric) | 채점 방법의 비교 | UNVERIFIED |
| E-F07-02 | 그림 7-2 | [ch07.html / rubric](../../src/chapters/ch07.html#rubric) | 기준표 채점의 흐름 | UNVERIFIED |
| E-T07-05 | 표 7-5 | [ch07.html / rubric](../../src/chapters/ch07.html#rubric) | 그림 7-2의 구성 요소 | UNVERIFIED |
| E-T07-06 | 표 7-6 | [ch07.html / example](../../src/chapters/ch07.html#example) | 변경 요청 사항의 검증 설계 | UNVERIFIED |
| E-T07-07 | 표 7-7 | [ch07.html / fail](../../src/chapters/ch07.html#fail) | 변경 요청 사항의 검증에서 생길 수 있는 실패를 예방하는 장치 | UNVERIFIED |
| E-T07-08 | 표 7-8 | [ch07.html / check](../../src/chapters/ch07.html#check) | 변경 요청 사항 완료의 확인 방법 | UNVERIFIED |
| E-T07-09 | 표 7-9 | [ch07.html / revision-application](../../src/chapters/ch07.html#revision-application) | 실행 제어의 평가 조건 | UNVERIFIED |
| E-T07-10 | 표 7-10 | [ch07.html / publishing-verification](../../src/chapters/ch07.html#publishing-verification) | 하네스 개선 장치의 확인 방법 | UNVERIFIED |
| E-F08-01 | 그림 8-1 | [ch08.html / kinds](../../src/chapters/ch08.html#kinds) | 세션 사이의 기록 흐름 | UNVERIFIED |
| E-T08-01 | 표 8-1 | [ch08.html / kinds](../../src/chapters/ch08.html#kinds) | 그림 8-1의 구성 요소 | UNVERIFIED |
| E-T08-02 | 표 8-2 | [ch08.html / kinds](../../src/chapters/ch08.html#kinds) | 기록의 세 종류 | UNVERIFIED |
| E-F08-02 | 그림 8-2 | [ch08.html / logs](../../src/chapters/ch08.html#logs) | 실행 로그와 추적 | UNVERIFIED |
| E-T08-03 | 표 8-3 | [ch08.html / logs](../../src/chapters/ch08.html#logs) | 그림 8-2의 구성 요소 | UNVERIFIED |
| E-T08-04 | 표 8-4 | [ch08.html / example](../../src/chapters/ch08.html#example) | 변경 요청 사항의 기록과 세션 2가 읽는 순서 | UNVERIFIED |
| E-T08-05 | 표 8-5 | [ch08.html / fail](../../src/chapters/ch08.html#fail) | 변경 요청 사항을 세션에 나눌 때 생길 수 있는 실패를 예방하는 장치 | UNVERIFIED |
| E-T08-06 | 표 8-6 | [ch08.html / check](../../src/chapters/ch08.html#check) | 기록과 인계의 확인 방법 | UNVERIFIED |
| E-T08-07 | 표 8-7 | [ch08.html / revision-application](../../src/chapters/ch08.html#revision-application) | 상태의 저장 위치와 확인 방법 | UNVERIFIED |
| E-T09-01 | 표 9-1 | [ch09.html / kinds](../../src/chapters/ch09.html#kinds) | 위험 관리의 세 가지 방법 | UNVERIFIED |
| E-F09-01 | 그림 9-1 | [ch09.html / isolation](../../src/chapters/ch09.html#isolation) | 권한 규칙과 격리 | UNVERIFIED |
| E-T09-02 | 표 9-2 | [ch09.html / isolation](../../src/chapters/ch09.html#isolation) | 그림 9-1의 구성 요소 | UNVERIFIED |
| E-F09-02 | 그림 9-2 | [ch09.html / cost](../../src/chapters/ch09.html#cost) | 비용 관리 기준 | UNVERIFIED |
| E-T09-03 | 표 9-3 | [ch09.html / cost](../../src/chapters/ch09.html#cost) | 그림 9-2의 구성 요소 | UNVERIFIED |
| E-T09-04 | 표 9-4 | [ch09.html / example](../../src/chapters/ch09.html#example) | 변경 요청 사항의 권한 규칙과 이유 | UNVERIFIED |
| E-T09-05 | 표 9-5 | [ch09.html / fail](../../src/chapters/ch09.html#fail) | 변경 요청 사항에서 생길 수 있는 실패를 예방하는 장치 | UNVERIFIED |
| E-T09-06 | 표 9-6 | [ch09.html / check](../../src/chapters/ch09.html#check) | 위험 관리의 확인 방법 | UNVERIFIED |
| E-T09-07 | 표 9-7 | [ch09.html / revision-application](../../src/chapters/ch09.html#revision-application) | 가드레일의 적용 위치 | UNVERIFIED |
| E-F10-01 | 그림 10-1 | [ch10.html / choice](../../src/chapters/ch10.html#choice) | 기준별 두 제품의 구현 | UNVERIFIED |
| E-T10-01 | 표 10-1 | [ch10.html / choice](../../src/chapters/ch10.html#choice) | 정책의 요구별 두 제품의 기본 동작과 추가 설정 | UNVERIFIED |
| E-T10-02 | 표 10-2 | [ch10.html / example](../../src/chapters/ch10.html#example) | 변경 요청 사항의 두 정책에 대한 두 제품의 설정과 결과 | UNVERIFIED |
| E-T10-03 | 표 10-3 | [ch10.html / fail](../../src/chapters/ch10.html#fail) | 정책을 다른 제품으로 옮길 때 생길 수 있는 실패를 예방하는 장치 | UNVERIFIED |
| E-T10-04 | 표 10-4 | [ch10.html / check](../../src/chapters/ch10.html#check) | 두 제품 설정의 확인 방법 | UNVERIFIED |
| E-T10-05 | 표 10-5 | [ch10.html / revision-application](../../src/chapters/ch10.html#revision-application) | 하네스 구현 방식의 선택 기준 | UNVERIFIED |

합계: 70개 표, 22개 그림. 본 목록은 개별 검수의 시작점이며 원고, 그림 또는 승인 기준을 변경하지 않는다.
