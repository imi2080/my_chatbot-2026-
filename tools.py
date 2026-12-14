# 6장: 챗봇이 쓸 수 있는 도구(함수)와 그 설명서
import random
from datetime import datetime, timedelta, timezone


def get_time():
    # 지금 한국 날짜와 시각을 알려 준다.
    now = datetime.now(timezone(timedelta(hours=9)))
    days = ["월", "화", "수", "목", "금", "토", "일"]
    date = f"{now.year}년 {now.month}월 {now.day}일 {days[now.weekday()]}요일"
    return f"{date} {now.hour}시 {now.minute}분"


def roll_dice(count=1):
    # 주사위를 count개 굴려 결과를 알려 준다(1~5개).
    count = max(1, min(int(count), 5))
    results = [random.randint(1, 6) for _ in range(count)]
    return f"주사위 결과: {results}, 합계: {sum(results)}"


def count_letters(text):
    # 공백을 포함한 문자열 길이를 돌려준다. (6.2 추가 실습)
    return f"글자 수: {len(text)}자"


# AI에게 보여 줄 도구 설명서. AI는 이것을 읽고 언제 어떤 도구를 쓸지 정한다.
tool_specs = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "지금 한국의 날짜, 요일, 시각을 알려 준다.",
            "parameters": {"type": "object", "properties": {}}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "roll_dice",
            "description": "주사위를 굴린다. 게임이나 순서 정하기에 쓴다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "count": {"type": "integer", "description": "굴릴 주사위 개수(1~5)"}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "count_letters",
            "description": "사용자가 준 문장의 글자 수를 공백 포함하여 센다.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "글자 수를 셀 문장"}
                },
                "required": ["text"]
            }
        }
    }
]

# 도구 이름과 실제 파이썬 함수를 짝지어 둔다.
tool_functions = {
    "get_time": get_time,
    "roll_dice": roll_dice,
    "count_letters": count_letters,
}
