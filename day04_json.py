import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)

ticket_text = "我昨天买的会员到现在还没到账，付款成功的，订单号 A20261216001，麻烦尽快处理！这已经是第二次问了。"

prompt = f"""你是客服工单分类助手。请从下面的用户留言中提取信息，只输出一个 JSON 对象，不要输出任何解释，也不要加 markdown 代码块。
JSON 必须包含这 4 个字段：
- "title": 一句话标题（不超过 15 个字）
- "category": 只能是 "billing"、"account"、"bug"、"other" 之一
- "priority": 只能是 1（急）、2（中）、3（低）
- "summary": 一句话摘要（不超过 40 个字）

用户留言：{ticket_text}"""

resp = client.chat.completions.create(
    model=os.getenv("DEEPSEEK_MODEL"),
    messages=[
        {"role": "system", "content": "你只输出合法的 JSON，不输出其他任何内容。"},
        {"role": "user", "content": prompt},
    ],
    extra_body={"thinking": {"type": "enabled"}, "reasoning_effort": "medium"},
)

text = resp.choices[0].message.content.strip()

print("---- 模型原始输出 ----")
print(text)

# 模型偶尔会多包一层 ```json 代码块，清理掉再解析
if "```" in text:
    text = text.split("```")[1]
    if text.startswith("json"):
        text = text[4:]
    text = text.strip()

print("---- 解析后的结果 ----")
data = json.loads(text)
print(data)
print("标题：", data["title"])
print("分类：", data["category"])
print("优先级：", data["priority"])
