# 6장: 도구를 쓰고, 안전 장치를 갖춘 완성판 챗봇 서비스
import json
import os
import sys
import uuid

from flask import Flask, jsonify, render_template, request, session

import characters
from knowledge import KNOWLEDGE
from common import client, model
from tools import tool_functions, tool_specs

application = Flask(__name__)
application.secret_key = os.urandom(16)    # 사용자 번호를 담는 쿠키를 잠그는 열쇠
system_text = characters.SYSTEM_ROLE + "\n[참고 정보]\n" + KNOWLEDGE + "\n[규칙] 자료에 없는 사실은 지어내지 않는다."

MAX_LENGTH = 500        # 한 번에 보낼 수 있는 글자 수 (안전 장치)
KEEP_MESSAGES = 20      # AI에게 보낼 최근 대화 개수 (안전 장치)

conversations = {}      # 사용자별 대화 기록 {사용자 번호: 대화 리스트} (안전 장치)


def my_messages():
    # 안전 장치: 브라우저마다 번호를 붙여 사람마다 대화를 따로 저장한다.
    if "user_id" not in session:
        session["user_id"] = uuid.uuid4().hex
    user_id = session["user_id"]
    if user_id not in conversations:
        conversations[user_id] = [{"role": "system", "content": system_text}]
    return conversations[user_id]


def check_safety(text):
    # 안전 장치: 나쁜 내용인지 OpenAI의 무료 검사 도구(Moderation)로 확인한다.
    # 결과는 "ok"(안전), "harmful"(나쁜 내용), "error"(검사 실패) 중 하나다.
    try:
        result = client.moderations.create(model="omni-moderation-latest", input=text)
    except Exception as e:
        print("안전 검사 오류:", type(e).__name__, e)
        return "error"      # 검사를 못 했으면 안전하다고 보지 않는다
    return "harmful" if result.results[0].flagged else "ok"


def recent_messages(messages):
    # 안전 장치: 시스템 프롬프트 + 최근 대화만 보낸다.
    # 대화가 길어져도 요금과 속도가 일정하다.
    recent = messages[1:][-KEEP_MESSAGES:]
    while recent and recent[0]["role"] != "user":    # 사용자 말로 시작하게 맞춘다
        recent.pop(0)
    return [messages[0]] + recent


def run_tool(call):
    # 도구: AI가 요청한 도구를 실행한다. 문제가 생기면 오류 내용을 글로 돌려준다.
    name = call.function.name
    func = tool_functions.get(name)
    if func is None:
        result = f"도구 오류: '{name}' 도구는 없습니다."
    else:
        try:
            args = json.loads(call.function.arguments or "{}")
            result = str(func(**args))
        except json.JSONDecodeError:
            result = "도구 오류: 도구에 넘긴 값의 형식이 잘못되었습니다."
        except (TypeError, ValueError) as e:
            result = f"도구 오류: 도구에 넘긴 값이 맞지 않습니다. ({e})"
        except Exception as e:                       # 내가 만든 도구 함수 안의 실수
            result = f"도구 오류: 도구를 실행하다 문제가 생겼습니다. ({type(e).__name__})"
    print(f"[도구 사용] {name}({call.function.arguments}) → {result}")
    return result


def ask_ai(chat_messages):
    # 도구: AI에게 묻고, 도구가 필요하다고 하면 도구를 실행한 뒤 다시 묻는다.
    response = client.chat.completions.create(
        model=model.basic, messages=chat_messages,
        temperature=characters.TEMPERATURE, tools=tool_specs
    )
    message = response.choices[0].message
    if not message.tool_calls:                       # 도구가 필요 없으면 바로 답한다
        return message.content

    chat_messages.append({                           # AI의 도구 요청을 대화에 붙인다
        "role": "assistant", "content": message.content,
        "tool_calls": [call.model_dump() for call in message.tool_calls]
    })
    for call in message.tool_calls:                  # 요청받은 도구를 하나씩 실행한다
        chat_messages.append({"role": "tool", "tool_call_id": call.id,
                              "content": run_tool(call)})

    response = client.chat.completions.create(       # 도구 결과를 보고 최종 답을 만든다
        model=model.basic, messages=chat_messages, temperature=characters.TEMPERATURE
    )
    return response.choices[0].message.content


@application.route("/")
@application.route("/chat-app")
def chat_app():
    return render_template("chat.html", name=characters.BOT_NAME,
                           emoji=characters.BOT_EMOJI, image=characters.BOT_IMAGE,
                           greeting=characters.GREETING)


@application.route("/chat-api", methods=["POST"])
def chat_api():
    user_text = str((request.get_json(silent=True) or {}).get("request_message", "")).strip()

    # 안전 장치: 빈 메시지, 너무 긴 메시지, 나쁜 내용을 먼저 걸러 낸다.
    if not user_text:
        return jsonify({"response_message": "메시지를 입력해 줘!"})
    if len(user_text) > MAX_LENGTH:
        return jsonify({"response_message":
                        f"너무 길어! {MAX_LENGTH}자 이내로 나눠서 보내 줘."})
    safety = check_safety(user_text)
    if safety == "harmful":
        return jsonify({"response_message":
                        "그 이야기는 내가 도와주기 어려워. 다른 이야기를 해 볼까? "
                        "힘든 일이 있다면 선생님이나 보호자에게 꼭 이야기해 줘."})
    if safety == "error":
        return jsonify({"response_message":
                        "지금은 안전 검사를 할 수 없어. 잠시 뒤에 다시 보내 줘."})

    messages = my_messages()
    messages.append({"role": "user", "content": user_text})
    try:
        response_message = ask_ai(recent_messages(messages))
    except Exception as e:
        # 안전 장치: 인터넷이 끊기거나 키가 잘못되어도 서버가 멈추지 않게 한다.
        print("오류:", type(e).__name__, e)
        messages.pop()                               # 답을 못 받은 질문은 기록에서 뺀다
        return jsonify({"response_message":
                        "앗, 지금은 대답하기 어려워. 잠시 뒤에 다시 말해 줘!"})

    messages.append({"role": "assistant", "content": response_message})
    return jsonify({"response_message": response_message})


@application.route("/reset", methods=["POST"])
def reset():
    # '새 대화' 버튼: 내 대화에서 시스템 프롬프트만 남기고 지운다.
    del my_messages()[1:]
    return jsonify({"ok": True})


if __name__ == "__main__":
    # python application.py 5001 처럼 실행하면 포트 번호를 바꿀 수 있다
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    # debug=True: 코드를 고치면 서버가 저절로 다시 시작된다
    application.run(debug=True, port=port)
