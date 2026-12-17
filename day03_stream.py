import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)

stream = client.chat.completions.create(
    model=os.getenv("DEEPSEEK_MODEL"),
    messages=[
        {"role": "system", "content": "你是一个耐心、讲人话的 AI 应用开发助教。"},
        {"role": "user", "content": "用 5 句话解释什么是 RAG，给一个完全的新人听。"},
    ],
    stream=True,
    extra_body={"thinking": {"type": "enabled"}, "reasoning_effort": "medium"},
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)

print()
