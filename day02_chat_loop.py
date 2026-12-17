import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)
model = os.getenv("DEEPSEEK_MODEL")

messages = [
    {"role": "system", "content": "你是一个耐心、讲人话的 AI 应用开发助教。"},
]

print("开始聊天，输入 exit 退出")

while True:
    user_text = input("你：")
    if user_text.strip().lower() == "exit":
        break

    messages.append({"role": "user", "content": user_text})

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        extra_body={"thinking": {"type": "enabled"}, "reasoning_effort": "medium"},
    )

    answer = resp.choices[0].message.content
    print("AI：" + answer)
    print("  [本轮 total_tokens: %s]" % resp.usage.total_tokens)

    messages.append({"role": "assistant", "content": answer})
