# 给 AI 提供上下文的技巧
# Vibecoding 中，你给 AI 的指令质量直接决定代码质量。
# 这个文件整理了最有效的提示词模式。

# ============================================================
# 1. 好的提示词 vs 差的提示词
# ============================================================

prompt_examples = {
    "写函数": {
        "差": "写一个处理用户数据的函数",
        "好": """
写一个 Python 函数 process_user_data，要求：
- 输入：用户列表，每个用户是 dict，包含 id(int)、name(str)、score(float)
- 输出：按 score 降序排列的列表，只保留 score > 60 的用户
- 使用类型标注
- 函数要有 docstring
""",
    },
    "修复 bug": {
        "差": "这段代码有 bug，帮我修一下",
        "好": """
这段代码运行时报错：KeyError: 'email'
错误发生在处理用户列表时，有些用户没有 email 字段。
请修复这个问题，不存在 email 时用 None 代替。

```python
def get_emails(users):
    return [user['email'] for user in users]
```
""",
    },
    "添加功能": {
        "差": "给我的代码加个缓存",
        "好": """
给下面这个函数加上缓存功能：
- 使用 functools.lru_cache，最多缓存 128 个结果
- 或者使用字典手动实现缓存（如果 lru_cache 不适用）
- 缓存 key 是函数参数的组合

```python
def fetch_user_profile(user_id: int) -> dict:
    # 模拟耗时的数据库查询
    time.sleep(1)
    return {"id": user_id, "name": f"User {user_id}"}
```
""",
    },
}

for topic, examples in prompt_examples.items():
    print(f"\n主题：{topic}")
    print(f"差的提示词：{examples['差']}")
    print(f"好的提示词：{examples['好']}")

# ============================================================
# 2. 提供代码上下文的模式
# ============================================================

print("\n" + "="*60)
print("提供上下文的模式：")

context_patterns = """
模式 1：说清楚现有代码结构
---
"我有一个 FastAPI 项目，结构如下：
- main.py 注册路由
- services/chat.py 处理 AI 对话
- models/message.py 定义数据结构
请在 services/chat.py 中添加..."

模式 2：贴出相关代码
---
"这是我的 ChatService 类：
[贴代码]
请添加一个 stream_chat 方法，支持流式输出..."

模式 3：说明技术栈
---
"技术栈：Python 3.11, FastAPI, SQLAlchemy, PostgreSQL
请帮我..."

模式 4：说明错误信息
---
"运行时报这个错误：
[贴错误 Traceback]
相关代码：
[贴代码]
请帮我分析原因并修复..."

模式 5：说明期望行为
---
"当前行为：函数返回所有用户
期望行为：只返回 active=True 的用户，并按 created_at 降序排列
请修改 get_users 函数..."
"""

print(context_patterns)

# ============================================================
# 3. 告诉 AI 你想要的代码风格
# ============================================================

style_preferences = """
代码风格提示词模板：
---
"请使用：
- Python 类型标注（所有参数和返回值）
- dataclass 或 Pydantic 模型（而不是普通 dict）
- 异步函数（async/await）
- 中文注释
- 不要过度封装，保持简单直接"
"""

print(style_preferences)

# ============================================================
# 4. 迭代改进的提示词
# ============================================================

iteration_prompts = """
生成代码后的迭代方式：

初始：
"帮我写一个用户注册 API"

优化轮 1：
"加上邮箱格式验证"

优化轮 2：
"如果邮箱已存在，返回 409 Conflict 错误，错误信息要清晰"

优化轮 3：
"加上密码强度验证：至少 8 位，包含字母和数字"

优化轮 4：
"密码要加密存储（用 bcrypt），不能存明文"

这种渐进式方式比一次说清楚所有需求更可控。
"""

print(iteration_prompts)

# ============================================================
# 5. 让 AI 解释代码的提示词
# ============================================================

explain_prompts = """
读不懂 AI 生成的代码时：

"解释这段代码做了什么，每个关键行加上注释："
[贴代码]

"这里的 @app.middleware('http') 是什么意思？"

"yield db 这种写法是什么模式？为什么这样写？"

"这个 Depends() 是如何工作的？"

"为什么用 async with 而不是 with？"
"""

print(explain_prompts)
