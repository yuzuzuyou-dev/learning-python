# 理解 AI 生成的项目结构
# 当你让 AI 帮你创建一个完整项目时，它会生成一堆文件。
# 这个文件帮你理解每种文件的作用，让你不再懵圈。

# ============================================================
# 1. 典型 AI 项目结构解读
# ============================================================

PROJECT_STRUCTURE_EXPLANATION = {
    "聊天机器人项目": {
        "典型结构": """
chatbot/
├── main.py              ← 程序入口，运行这个文件
├── config.py            ← 配置管理（模型、参数等）
├── .env                 ← 密钥（不提交 git！）
├── .env.example         ← 密钥模板（可以提交）
├── .gitignore           ← git 忽略规则
├── requirements.txt     ← 依赖列表
├── README.md            ← 项目说明
│
├── models/              ← Pydantic 数据模型
│   └── message.py
│
├── services/            ← 业务逻辑
│   ├── ai_client.py    ← AI API 调用
│   └── memory.py       ← 对话记忆
│
└── utils/               ← 工具函数
    └── helpers.py
""",
        "关键文件": {
            "main.py": "找它看程序从哪里开始运行",
            "requirements.txt": "看它知道需要安装什么包",
            ".env": "在这里填入你的 API Key",
            "config.py": "在这里修改模型名称、参数等",
        }
    },

    "FastAPI 后端项目": {
        "典型结构": """
backend/
├── main.py              ← FastAPI 应用创建和路由注册
├── database.py          ← 数据库连接配置
├── .env                 ← 环境变量
├── requirements.txt     ← 依赖
│
├── models/
│   ├── user.py         ← 数据库模型（SQLAlchemy）
│   └── post.py
│
├── schemas/             ← Pydantic 模型（API 数据结构）
│   ├── user.py
│   └── post.py
│
├── routers/             ← 路由（每个文件一个功能模块）
│   ├── users.py
│   └── posts.py
│
├── services/            ← 业务逻辑（从路由中抽出来）
│   └── user_service.py
│
└── dependencies.py      ← 依赖注入（认证、数据库会话等）
""",
        "关键文件": {
            "main.py": "看路由是怎么注册的，哪些中间件被使用",
            "schemas/": "看 API 的输入输出数据结构",
            "routers/": "每个文件对应一个功能模块的 API",
        }
    }
}

for project_type, info in PROJECT_STRUCTURE_EXPLANATION.items():
    print(f"\n{'='*50}")
    print(f"项目类型：{project_type}")
    print(info["典型结构"])
    print("关键文件：")
    for file, desc in info["关键文件"].items():
        print(f"  {file}: {desc}")

# ============================================================
# 2. requirements.txt 解读
# ============================================================

print("\n" + "="*50)
print("requirements.txt 常见包解读：")

common_packages = {
    "anthropic": "Claude API 官方客户端",
    "openai": "OpenAI API 官方客户端",
    "fastapi": "现代 Web API 框架",
    "uvicorn": "FastAPI 的 ASGI 服务器（用来运行 FastAPI）",
    "pydantic": "数据验证库（FastAPI 必用）",
    "requests": "HTTP 请求库（同步）",
    "httpx": "HTTP 请求库（支持同步和异步）",
    "python-dotenv": "加载 .env 文件",
    "sqlalchemy": "SQL 数据库 ORM",
    "alembic": "数据库迁移工具",
    "pytest": "测试框架",
    "black": "代码格式化工具",
    "pydantic-settings": "基于 Pydantic 的配置管理",
    "langchain": "LLM 应用开发框架",
    "chromadb": "向量数据库（用于 RAG）",
    "tiktoken": "Token 计数工具（OpenAI 出品）",
}

for pkg, desc in common_packages.items():
    print(f"  {pkg:25} → {desc}")

# ============================================================
# 3. 快速定位 AI 生成代码中的关键部分
# ============================================================

print("\n" + "="*50)
print("快速定位策略：")
print("""
当 AI 给你一堆代码时，按这个顺序看：

1. 先看 README.md
   → 了解项目是什么，怎么运行

2. 看 requirements.txt
   → 知道要 pip install 什么

3. 看 .env.example
   → 知道要设置哪些环境变量，复制为 .env 填入真实值

4. 看 main.py（或 app.py）
   → 找程序入口，看路由注册，了解整体结构

5. 看你最关心的功能对应的文件
   → 比如 AI 对话逻辑通常在 services/ai_client.py 或类似位置

6. 遇到不懂的代码，直接贴给 AI 问
   → "这段代码是做什么的？" / "这里的 Depends() 是什么意思？"
""")

# ============================================================
# 4. 最小可运行项目模板
# ============================================================

MINIMAL_PROJECT = """
# 让 AI 帮你生成完整项目时的推荐提示词：

prompt = '''
帮我创建一个 Python 项目，要求：
1. 使用 FastAPI 框架
2. 集成 Claude API（anthropic 库）
3. 功能：一个聊天接口 POST /chat，接收消息，返回 AI 回复
4. 包含：main.py、.env.example、requirements.txt、README.md
5. 密钥从环境变量读取
6. 代码要有中文注释
'''
"""

print(MINIMAL_PROJECT)
