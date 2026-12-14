# 2장: AI에게 질문 하나를 보내고 답을 받는다.
from common import client, model     # common.py에서 접속 도구와 모델 이름을 가져온다

question = "고등학생이 파이썬을 배우면 좋은 점 세 가지를 짧게 알려 줘."

response = client.chat.completions.create(
    model=model.basic,                         # 사용할 AI 모델 (common.py에 적어 둔 이름)
    messages=[{"role": "user", "content": question}]
)

answer = response.choices[0].message.content   # 응답에서 답변 글만 꺼낸다
print("질문:", question)
print("답변:", answer)
