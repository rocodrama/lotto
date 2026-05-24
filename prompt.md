Python 기반 로또 자동 구매 보조 시스템을 만들어줘.

기술스택:

* FastAPI
* Jinja2
* HTMX
* SQLite
* APScheduler
* Discord Bot

목표:

* 매주 로또를 자동 구매 보조
* 회차당 1회만 구매 가능
* 중복 구매 절대 금지
* 회차당 정확히 5게임(5000원)만 구매
* 동행복권 계정은 이미 충전되어 있음

핵심 요구사항:

1. 회차 관리

* 현재 로또 회차 조회
* 이번 회차 이미 구매했는지 확인
* 이미 구매했다면 즉시 중단
* 중복 실행 방지 lock 필요
* DB unique constraint 사용

2. 번호 생성 규칙

* 1~45 숫자 중 6개
* 중복 숫자 금지
* 역대 1등 당첨번호와 완전히 동일한 조합은 제외
* 사용자가 고정 숫자 세트를 설정할 수 있음
* 고정 숫자가 존재하면 최소 1게임은 반드시 포함
* 총 5게임 생성

3. 구매 기록

* 회차별 구매 번호 저장
* 구매 시간 저장
* 구매 성공/실패 상태 저장
* 회차별 조회 가능

4. Discord Bot 기능

* slash command 사용
* /lotto status
* /lotto generate
* /lotto history
* /lotto buy

5. 웹 UI 기능

* 설정 페이지
* 동행복권 아이디 입력
* 동행복권 비밀번호 입력
* 고정 숫자 설정
* 이번 회차 구매 여부 표시
* 이번 회차 구매 번호 표시
* 회차별 구매 내역 조회

6. 보안 요구사항

* 비밀번호 평문 저장 금지
* cryptography.Fernet 사용
* .env 사용
* 세션 관리 분리

7. 스케줄러

* APScheduler 사용
* 매주 금요일 저녁 자동 실행
* 구매 전 Discord 알림 전송
* 사용자가 승인하면 구매 진행

8. 프로젝트 구조
   아래 구조 기반으로 생성:

lotto-auto/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── db.py
│   ├── models.py
│   ├── scheduler.py
│   ├── services/
│   ├── routes/
│   ├── templates/
│   ├── static/
│   └── utils/
├── data/
├── requirements.txt
├── .env.example
└── README.md

추가 요구:

* SQLAlchemy 사용
* 코드 최대한 모듈화
* type hint 적용
* pydantic schema 사용
* Docker 실행 가능하게 작성
* requirements.txt 생성
* README 포함
* Discord bot token 환경변수 처리
* HTMX partial rendering 적용

구매 자동화는 실제 결제 실행 대신 purchase_service 내부 mock 함수로 우선 구현해줘.
