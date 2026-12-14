# 5장: 웹 브라우저에서 대화하는 챗봇 서비스 (기본판)
import sys

from flask import Flask, jsonify, render_template, request

import characters
from knowledge import KNOWLEDGE
from common import client, model

application = Flask(__name__)

system_text = characters.SYSTEM_ROLE + "\n[참고 정보]\n" + KNOWLEDGE + "\n[규칙] 자료에 없는 사실은 지어내지 않는다."
messages = [{"role": "system", "content": system_text}]


@application.route("/")
@application.route("/chat-app")
def chat_app():
    # 채팅 화면: templates/chat.html에 챗봇 이름, 이모지, 그림, 인사말을 넣어 보여 준다.
    return render_template("chat.html", name=characters.BOT_NAME,
                           emoji=characters.BOT_EMOJI, image=characters.BOT_IMAGE,
                           greeting=characters.GREETING)


@application.route("/chat-api", methods=["POST"])
def chat_api():
    # 화면에서 보낸 메시지(request_message)를 받아 AI의 답(response_message)을 돌려준다.
    request_message = request.json["request_message"]
    print("request_message:", request_message)
    messages.append({"role": "user", "content": request_message})
    response = client.chat.completions.create(
        model=model.basic,
        messages=messages,
        temperature=characters.TEMPERATURE
    )
    response_message = response.choices[0].message.content
    messages.append({"role": "assistant", "content": response_message})
    print("response_message:", response_message)
    return jsonify({"response_message": response_message})


if __name__ == "__main__":
    # python application_basic.py 5001 처럼 실행하면 포트 번호를 바꿀 수 있다
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    # debug=True: 코드를 고치면 서버가 저절로 다시 시작된다
    application.run(debug=True, port=port)
