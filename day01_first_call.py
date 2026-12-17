import os
from dotenv import load_dotenv
from openai import OpenAI

# 1) 把 .env 里的三个变量读进内存（Key 不写死在代码里）
load_dotenv()

# 2) 建一个指向 DeepSeek 的客户端
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)

# 3) 发一次对话：system 给模型设定角色，user 是你的问题
resp = client.chat.completions.create(
    model=os.getenv("DEEPSEEK_MODEL"),
    messages=[
        {"role": "system", "content": "你是一个耐心、讲人话的 AI 应用开发助教。"},
        {"role": "user", "content": "你好，请用一句话介绍你自己，并告诉我你能帮我做什么。"},
    ],
    extra_body={"thinking": {"type": "enabled"}, "reasoning_effort": "high"},
)

# 4) 打印回答和 token 用量
print(resp.choices[0].message.content)
print("---- tokens ----")
print(resp.usage)
