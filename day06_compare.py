import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL"),
)
MODEL = os.getenv("DEEPSEEK_MODEL")

question = "一个水池有甲乙两根进水管，甲单独开 6 小时注满，乙单独开 3 小时注满。两管同时开，几小时注满？"


def run(name, extra=None):
    t0 = time.time()
    kwargs = {
        "model": MODEL,
        "messages": [{"role": "user", "content": question}],
    }
    if extra:
        kwargs["extra_body"] = extra
    resp = client.chat.completions.create(**kwargs)
    seconds = time.time() - t0
    u = resp.usage
    print("====", name, "====")
    print("耗时: %.1f 秒" % seconds)
    print("token: prompt=%s, completion=%s, total=%s" % (u.prompt_tokens, u.completion_tokens, u.total_tokens))
    print("耗时明细:", getattr(u.completion_tokens_details, "reasoning_tokens", None))
    print("回答:", resp.choices[0].message.content.strip())
    print()


run("A 默认（不传 thinking）")
run("B thinking=on, effort=medium", {"thinking": {"type": "enabled"}, "reasoning_effort": "medium"})
run("C thinking=on, effort=high", {"thinking": {"type": "enabled"}, "reasoning_effort": "high"})
run("D thinking=disabled", {"thinking": {"type": "disabled"}})
