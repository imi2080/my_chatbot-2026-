# 2장: 여러 파일이 함께 쓰는 설정. 모델을 바꿀 때는 이 파일만 고친다.
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                    # .env 파일에 저장된 API 키를 읽어 온다


class Model:
    basic = "gpt-4o-mini"        # 기본으로 쓸 AI 모델의 이름
    search = "gpt-6-luna"        # 부록 F: 인터넷 검색에 쓸 모델


model = Model()                   # 다른 파일에서는 model.basic 으로 모델 이름을 쓴다

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(".env 파일에 OPENAI_API_KEY가 설정되어 있지 않습니다.")

client = OpenAI(api_key=api_key, timeout=30.0, max_retries=1)   # OpenAI에 접속하는 도구
