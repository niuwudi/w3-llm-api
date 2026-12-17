import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)

material = """《公司差旅报销制度（2026 版）》摘录：
1. 出差住宿标准：一线城市（北京、上海、广州、深圳）每人每晚不超过 500 元，其他城市不超过 350 元。
2. 出差交通：高铁二等座、经济舱机票可报销。
3. 报销需在出差结束后 15 个工作日内提交。"""

system_prompt = """你是一名严谨的企业制度问答助手。
规则：
1. 只根据【资料】回答；可以做简单的含义对应（例如资料说"一线城市"时，上海属于一线城市），但不要编造资料里没有的规定。
2. 如果资料里没有答案，就回答："资料中没有这条信息。"
3. 回答结尾用括号注明依据的条款编号，例如（依据第 1 条）。"""


def ask(question):
    resp = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL"),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"【资料】\n{material}\n\n【问题】{question}"},
        ],
        extra_body={"thinking": {"type": "enabled"}, "reasoning_effort": "medium"},
    )
    return resp.choices[0].message.content.strip()


questions = [
    "去上海出差，住宿一晚最多能报多少？",
    "出差期间每天的餐补是多少钱？",
]

for q in questions:
    print("问：" + q)
    print("答：" + ask(q))
    print("-" * 40)
