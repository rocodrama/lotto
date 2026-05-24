# Lotto Auto

Python 기반 로또 자동 구매 보조 시스템입니다.

## 현재 상태

이 저장소는 학습하면서 구현하기 위한 초기 폴더 구조와 최소 코드만 포함합니다.

## 실행 준비

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

## 다음 구현 대상

1. SQLAlchemy 모델과 DB 초기화
2. 현재 로또 회차 계산 또는 조회
3. 번호 생성 규칙 강화
4. mock 구매 기록 저장
5. Jinja2/HTMX 웹 화면
6. Discord slash command
7. APScheduler 자동 실행
