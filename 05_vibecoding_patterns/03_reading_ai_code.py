# 系统性读懂 AI 生成代码的方法
# Vibecoding 的核心技能：看到一段陌生代码，能快速理解它在做什么

# ============================================================
# 1. 读代码的系统方法
# ============================================================

reading_strategy = """
读 AI 代码的五步法：

第 1 步：看导入（import）
→ 知道用了哪些库，推断大概功能
→ 看到 fastapi → 这是个 Web API
→ 看到 anthropic → 这里调用 Claude
→ 看到 sqlalchemy → 这里操作数据库

第 2 步：找主函数或主入口
→ if __name__ == "__main__":
→ app = FastAPI()
→ 函数签名（参数和返回值）

第 3 步：读函数/类的"骨架"（先不看细节）
→ 函数叫什么名字？
→ 接收什么参数？
→ 返回什么？
→ 大概做了几件事？

第 4 步：理解关键代码行
→ 遇到不懂的，先猜，再问 AI 确认
→ 看变量名，通常能猜出意图

第 5 步：运行并观察行为
→ 跑起来看输出
→ 改一个参数看变化
→ 故意传错误参数看报错
"""

print(reading_strategy)

# ============================================================
# 2. 常见代码模式快速识别
# ============================================================

import json
from typing import Optional, List

# 模式 1：上下文管理器（with 语句）
print("\n模式 1：上下文管理器")
code1 = """
with open("file.txt") as f:
    data = f.read()
"""
print("这是什么：自动管理资源（文件、数据库连接等）")
print("等价于：打开 → 使用 → 自动关闭，即使发生错误也会关闭")
print(code1)

# 模式 2：列表推导式
print("模式 2：列表推导式")
code2 = """
active_users = [u for u in users if u["active"]]
emails = [u["email"] for u in active_users]
"""
print("这是什么：过滤/转换列表的简洁写法")
print("读法：把 users 列表里每个 u，如果 u['active'] 为真，就放进结果")
print(code2)

# 模式 3：字典解包
print("模式 3：字典解包（**）")
code3 = """
defaults = {"model": "claude-3", "temperature": 0.7}
overrides = {"temperature": 0.9, "max_tokens": 1000}
config = {**defaults, **overrides}
# 结果：{"model": "claude-3", "temperature": 0.9, "max_tokens": 1000}
"""
print("这是什么：合并字典，后面的会覆盖前面的同名 key")
print(code3)

# 模式 4：装饰器
print("模式 4：装饰器（@something）")
code4 = """
@app.get("/users")          # 注册 GET /users 路由
@require_auth               # 要求认证
@cache(ttl=60)             # 缓存 60 秒
def get_users():
    ...
"""
print("这是什么：对函数进行增强或注册，从下往上读（先 cache，再 require_auth，再注册路由）")
print(code4)

# 模式 5：async/await
print("模式 5：async/await")
code5 = """
async def fetch_data():
    result = await api_client.get("/data")  # 等待 I/O 完成，不阻塞
    return result
"""
print("这是什么：异步 I/O，等待网络/文件操作时让出 CPU 给其他任务")
print(code5)

# 模式 6：Pydantic 模型
print("模式 6：Pydantic 模型")
code6 = """
class UserCreate(BaseModel):
    name: str
    email: str
    age: Optional[int] = None
"""
print("这是什么：数据结构定义 + 自动验证。创建实例时自动检查类型和约束")
print(code6)

# 模式 7：yield（生成器）
print("模式 7：yield / 依赖注入中的 yield")
code7 = """
def get_db():
    db = SessionLocal()
    try:
        yield db    # 把 db 传给调用方使用
    finally:
        db.close()  # 调用方用完后执行清理
"""
print("这是什么：FastAPI 依赖注入中，yield 前是准备，yield 后是清理")
print(code7)

# ============================================================
# 3. 实战：读一段完整的 AI 生成代码
# ============================================================

print("\n" + "="*60)
print("实战演练：逐步解读这段代码")

example_code = '''
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/{user_id}", response_model=UserSchema)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
'''

analysis = """
逐步分析：

1. 导入：FastAPI + SQLAlchemy 数据库 → 这是带数据库的 Web API

2. get_db() 函数：
   - 用 yield 语法（依赖注入模式）
   - 创建数据库连接 → 给出去用 → 结束后关闭
   - 保证数据库连接用完就关

3. @app.get("/users/{user_id}") 装饰器：
   - 注册路由：GET 方法，URL 是 /users/123 这种
   - response_model=UserSchema：返回值会按 UserSchema 格式化

4. 函数参数：
   - user_id: int → 从 URL 路径里取，自动转成 int
   - db: Session = Depends(get_db) → 自动注入数据库连接

5. 函数体：
   - db.query(User).filter(...).first() → SQL: SELECT * FROM users WHERE id=? LIMIT 1
   - if not user → 没找到
   - raise HTTPException(404) → 返回 HTTP 404 错误

总结：这是一个"按 ID 查用户"的 API，带数据库访问和错误处理
"""

print(example_code)
print(analysis)

# ============================================================
# 4. 快问快答：遇到这些，怎么处理
# ============================================================

quick_qa = {
    "看到 Optional[str]": "这个值可以是字符串或者 None",
    "看到 **kwargs": "接收任意关键字参数，存成 dict",
    "看到 *args": "接收任意位置参数，存成 tuple",
    "看到 f'{变量}'": "f-string，字符串里嵌变量",
    "看到 [x for x in ...]": "列表推导式，生成新列表",
    "看到 {k: v for k, v in ...}": "字典推导式，生成新字典",
    "看到 await xxx": "等待这个异步操作完成",
    "看到 @app.get(...)": "注册 GET 路由",
    "看到 Depends(func)": "FastAPI 依赖注入，自动调用 func 获取依赖",
    "看到 raise HTTPException": "返回 HTTP 错误响应",
    "看到 response.raise_for_status()": "如果 HTTP 状态码不是 2xx 就抛异常",
    "看到 .model_dump()": "Pydantic 模型转 dict",
    "看到 Model.model_validate(data)": "dict 转 Pydantic 模型（带验证）",
}

print("\n快速参考：")
for pattern, explanation in quick_qa.items():
    print(f"  {pattern:40} → {explanation}")
