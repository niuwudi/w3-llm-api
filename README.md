# w3-llm-api

AI 应用开发 3 个月路线 · **W3（大模型 API + Prompt 工程）练习项目**

## 环境

- 解释器：系统 Python 3.14.4，虚拟环境 `.venv`（只在本项目内装包）
- 依赖：`openai`、`python-dotenv`
- 密钥：`.env`（已被 `.gitignore` 忽略，**绝不提交、不外发**）

## 常用命令（PowerShell）

```powershell
cd D:\ai-learning\w3-llm-api
.\.venv\Scripts\python.exe day01_first_call.py
.\.venv\Scripts\python.exe -m pip list
```

## .env 里有三个变量（值不要外发）

- `DEEPSEEK_API_KEY`：API Key
- `DEEPSEEK_BASE_URL`：https://api.deepseek.com
- `DEEPSEEK_MODEL`：deepseek-v4-pro

## 规矩

1. Key 只写在 `.env` 里，**不写进 .py 文件**，不贴到聊天里。
2. 提交前先 `git status`，确认 `.env` 不在列表里。
3. 脚本按天命名：`day01_first_call.py`、`day02_*.py`……
