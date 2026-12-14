# 나만의 챗봇 서비스 만들기 - 최종 코드 (my_chatbot)

교재 「나만의 챗봇 서비스 만들기」의 모든 코드를 한 폴더에 모은 완성본입니다.
tools.py에는 6.2 추가 실습의 count_letters 도구까지 들어 있습니다.

## 내려받기
- 이 페이지의 초록색 [Code] 버튼 → [Download ZIP] → 바탕화면에 압축 풀기
- 또는 git이 있으면: git clone (이 저장소 주소)
- .env 파일은 저장소에 없습니다. 아래 3번처럼 각자 만듭니다. 절대 GitHub에 올리지 않습니다.

## 처음 한 번
1. VS Code에서 압축을 푼 폴더(my_chatbot-main)를 엽니다.
2. 터미널(PowerShell)에서 차례로 입력합니다.
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install flask openai python-dotenv
3. 터미널에서 Copy-Item .env.example .env 를 입력해 .env 파일을 만들고,
   sk-proj-xxxx… 부분을 선생님이 준 키로 바꾸고 저장합니다.
   (API 키는 코드, 사진, 발표 화면, 메신저 어디에도 올리지 않습니다.)
4. python check_setup.py 로 [1/3]~[3/3]이 모두 OK인지 확인합니다.

## 실행 순서 (교재의 장)
- 2장  python step1_hello.py
- 3장  python step2_chat_loop.py
- 4장  python step3_character.py          (characters.py, knowledge.py 사용)
- 5장  python application_basic.py         → 브라우저 http://127.0.0.1:5000/chat-app
- 6장  python application.py               → 완성판 (도구 · 안전 장치 · 새 대화)
- 부록 F (선택)  python web_search.py      → 검색할 때마다 요금이 듭니다

## 내 챗봇으로 바꾸기 (핸드아웃 카드 ①~③)
- characters.py : 이름, 이모지, 인사말, TEMPERATURE, SYSTEM_ROLE
- knowledge.py  : 내 챗봇이 근거로 삼을 사실 5~10개 (출처와 날짜 포함)
- tools.py      : (선택) 함수, tool_specs, tool_functions 세 곳에 함께 추가
- 원래 캐릭터를 남기려면 먼저 Copy-Item characters.py characters_pai.py

서버를 끌 때는 서버 터미널에서 Ctrl + C를 누릅니다.
