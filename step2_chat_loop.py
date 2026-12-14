# 3장: 앞의 대화를 기억하면서 계속 대화한다.
from common import client, model

messages = []                  # 지금까지의 대화를 모두 담는 리스트

print("챗봇과 대화를 시작합니다. 끝내려면 '그만'을 입력하세요.")
while True:
    user_text = input("나: ")
    if user_text == "그만":
        print("대화를 마칩니다.")
        break

    messages.append({"role": "user", "content": user_text})        # 내 말을 기록

    response = client.chat.completions.create(
        model=model.basic,
        messages=messages                                          # 대화 전체를 보낸다
    )
    answer = response.choices[0].message.content

    messages.append({"role": "assistant", "content": answer})      # 챗봇의 말도 기록
    print("챗봇:", answer)
