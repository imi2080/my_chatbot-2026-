# 1장: 설치, API 키, AI 서버 연결을 세 단계로 나누어 확인한다.
import os
import sys

print("파이썬 위치:", sys.executable)    # .venv 안의 파이썬인지 확인한다

# [1/3] 라이브러리 설치
try:
    from dotenv import load_dotenv
    import flask
    import openai
    import pydantic_core    # openai가 쓰는 부품. Windows가 차단하는지 미리 확인한다
    import jiter
    print("[1/3] 라이브러리 설치: OK")
except ImportError as e:
    if "차단" in str(e) or "policy" in str(e).lower():
        print("[1/3] Windows가 라이브러리 파일을 차단했습니다:", e)
        print("부록 B의 '에러 상황 G'를 보고 requirements-safe.txt로 다시 설치하세요.")
    else:
        print("[1/3] 라이브러리가 없습니다:", e.name)
        print("가상환경을 켠 뒤 다음 명령을 실행하세요.")
        print("python -m pip install flask openai python-dotenv")
    raise SystemExit()

# [2/3] API 키 읽기
load_dotenv()                                # .env 파일의 내용을 읽어 온다
key = os.getenv("OPENAI_API_KEY")
if not key or "여기에" in key or "xxxx" in key:   # 예시 키를 바꾸지 않았는지 확인
    print("[2/3] API 키가 없습니다. .env 파일을 확인하세요. (부록 B 에러 상황 E)")
    raise SystemExit()
print("[2/3] API 키 읽기: OK (", key[:7] + "..." + key[-4:], ")")

# [3/3] AI 서버 연결 (모델 목록만 조회하므로 요금이 들지 않는다)
try:
    openai.OpenAI(api_key=key, timeout=30.0).models.list()
    print("[3/3] AI 서버 연결: OK")
except openai.AuthenticationError:
    print("[3/3] 키가 틀렸거나 폐기되었습니다. (부록 B 에러 상황 E)")
except openai.RateLimitError:
    print("[3/3] 사용량이 초과되었습니다. (부록 B 에러 상황 F)")
except openai.APIConnectionError:
    print("[3/3] AI 서버에 연결할 수 없습니다. 인터넷 연결을 확인하세요.")
