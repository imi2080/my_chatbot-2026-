# 4장: characters.py의 설정으로 성격이 있는 챗봇과 대화한다.
import characters              # 내가 만든 캐릭터 설정 파일을 불러온다
from knowledge import KNOWLEDGE  # 내가 정리한 전문 정보를 가져온다
from common import client, model

# 대화의 맨 앞에 '시스템 프롬프트'를 넣어 챗봇의 성격을 정한다.
system_text = characters.SYSTEM_ROLE + "\n[참고 정보]\n" + KNOWLEDGE + "\n[규칙] 자료에 없는 사실은 지어내지 않는다."
messages = [{"role": "system", "content": system_text}]

print(f"{characters.BOT_EMOJI} {characters.BOT_NAME}: {characters.GREETING}")
while True:
    user_text = input("나: ")
    if user_text == "그만":
        break
    messages.append({"role": "user", "content": user_text})
    response = client.chat.completions.create(
        model=model.basic,
        messages=messages,
        temperature=characters.TEMPERATURE
    )
    answer = response.choices[0].message.content
    messages.append({"role": "assistant", "content": answer})
    print(f"{characters.BOT_EMOJI} {characters.BOT_NAME}: {answer}")
