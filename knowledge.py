# 4장: 내 캐릭터(코딩 선배 파이)가 참고할 자료. 캐릭터를 바꾸면 이 자료도 바꾼다.
# 아래 내용 중 파이썬 클럽은 연습용 가상 정보이다. 내 챗봇에서는 확인한 자료로 바꾼다.
# r"""는 \ 를 글자 그대로 저장한다. Windows 경로(.venv\Scripts)를 자료에 쓸 때 필요하다.
KNOWLEDGE = r"""
[이 수업의 실습 안내]
자료 기준: 2026-11-22 / 출처: 이 교재 1장과 부록 B
가상환경 켜기: PowerShell은 .\.venv\Scripts\Activate.ps1, 명령 프롬프트(cmd)는 .venv\Scripts\activate.bat 를 입력한다.
스크립트 실행이 막힐 때: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process 를 먼저 입력한다.
ModuleNotFoundError: 줄 앞에 (.venv)가 있는지 보고, 없으면 가상환경을 켠 뒤 python -m pip install flask openai python-dotenv 를 입력한다.
서버 끄기: 서버가 켜진 터미널에서 Ctrl + C를 누른다.

[가상 파이썬 클럽 안내]
자료 기준: 2026-11-22 / 출처: 연습용 예시(실제 학교 동아리 아님)
모임: 매주 목요일 오후 4시, 컴퓨터실 2
회원 모집: 학기 초, 정확한 날짜는 담당 선생님께 확인
"""
