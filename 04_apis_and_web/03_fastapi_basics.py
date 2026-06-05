# FastAPI 基础
# Vibecoding 关联：AI 生成后端服务首选 FastAPI，
# 了解它的基本结构能让你快速看懂和修改 AI 生成的 API 代码

# 需要安装：pip install fastapi uvicorn pydantic

# 启动方式：uvicorn 03_fastapi_basics:app --reload
# 然后访问：http://localhost:8000/docs （自动生成的 API 文档，神器！）

from typing import Optional, List
from datetime import datetime

# ============================================================
# 1. 最简单的 FastAPI 应用
# ============================================================

try:
    from fastapi import FastAPI, HTTPException, Query, Path
    from pydantic import BaseModel, Field

    app = FastAPI(
        title="学习 API",
        description="这是一个用于演示 FastAPI 基础的示例",
        version="1.0.0"
    )

    # 最简单的路由
    @app.get("/")
    def root():
        return {"message": "Hello, FastAPI!"}

    @app.get("/hello/{name}")
    def hello(name: str):
        return {"message": f"你好，{name}！"}

    # ============================================================
    # 2. Pydantic 模型（AI 生成代码的核心）
    # ============================================================

    class UserCreate(BaseModel):
        name: str = Field(..., min_length=1, max_length=50, description="用户名")
        email: str = Field(..., description="邮箱")
        age: Optional[int] = Field(None, ge=0, le=150, description="年龄")

    class UserResponse(BaseModel):
        id: int
        name: str
        email: str
        age: Optional[int] = None
        created_at: datetime = Field(default_factory=datetime.now)

    class MessageCreate(BaseModel):
        content: str = Field(..., min_length=1, description="消息内容")
        role: str = Field(default="user", pattern="^(user|assistant)$")

    # ============================================================
    # 3. CRUD 路由（最常见的 API 结构）
    # ============================================================

    # 模拟数据库
    fake_db: dict[int, dict] = {}
    next_id = 1

    # CREATE
    @app.post("/users", response_model=UserResponse, status_code=201)
    def create_user(user: UserCreate):
        global next_id
        user_data = {
            "id": next_id,
            "name": user.name,
            "email": user.email,
            "age": user.age,
            "created_at": datetime.now()
        }
        fake_db[next_id] = user_data
        next_id += 1
        return user_data

    # READ（列表）
    @app.get("/users", response_model=List[UserResponse])
    def list_users(
        skip: int = Query(default=0, ge=0, description="跳过的条数"),
        limit: int = Query(default=10, le=100, description="返回的最大条数"),
        name: Optional[str] = Query(default=None, description="按名字过滤")
    ):
        users = list(fake_db.values())
        if name:
            users = [u for u in users if name.lower() in u["name"].lower()]
        return users[skip : skip + limit]

    # READ（单个）
    @app.get("/users/{user_id}", response_model=UserResponse)
    def get_user(user_id: int = Path(..., ge=1, description="用户 ID")):
        if user_id not in fake_db:
            raise HTTPException(status_code=404, detail=f"用户 {user_id} 不存在")
        return fake_db[user_id]

    # UPDATE
    @app.put("/users/{user_id}", response_model=UserResponse)
    def update_user(user_id: int, user: UserCreate):
        if user_id not in fake_db:
            raise HTTPException(status_code=404, detail=f"用户 {user_id} 不存在")
        fake_db[user_id].update(user.model_dump(exclude_none=True))
        return fake_db[user_id]

    # DELETE
    @app.delete("/users/{user_id}", status_code=204)
    def delete_user(user_id: int):
        if user_id not in fake_db:
            raise HTTPException(status_code=404, detail=f"用户 {user_id} 不存在")
        del fake_db[user_id]
        return None

    # ============================================================
    # 4. 依赖注入（AI 生成代码里常见的模式）
    # ============================================================

    from fastapi import Depends, Header

    def verify_api_key(x_api_key: str = Header(..., description="API Key")):
        """验证 API Key 的依赖函数"""
        if x_api_key != "secret-key":
            raise HTTPException(status_code=401, detail="无效的 API Key")
        return x_api_key

    # 需要认证的路由
    @app.get("/protected", dependencies=[Depends(verify_api_key)])
    def protected_route():
        return {"message": "你有权限访问这里"}

    # ============================================================
    # 5. 错误处理
    # ============================================================

    from fastapi import Request
    from fastapi.responses import JSONResponse

    @app.exception_handler(ValueError)
    async def value_error_handler(request: Request, exc: ValueError):
        return JSONResponse(
            status_code=400,
            content={"error": "数据验证失败", "detail": str(exc)}
        )

    # ============================================================
    # 6. 项目结构（真实项目的文件组织方式）
    # ============================================================
    #
    # 当 AI 生成完整项目时，通常是这种结构：
    #
    # project/
    # ├── main.py           ← FastAPI 应用入口
    # ├── models.py         ← Pydantic 模型（数据结构）
    # ├── routers/
    # │   ├── users.py      ← 用户相关路由
    # │   └── items.py      ← 物品相关路由
    # ├── database.py       ← 数据库连接
    # ├── dependencies.py   ← 依赖函数（认证等）
    # └── .env              ← 环境变量（API Key 等）
    #
    # main.py 里会 include routers：
    # from routers import users, items
    # app.include_router(users.router, prefix="/users", tags=["users"])

    print("FastAPI 应用已定义")
    print("运行命令: uvicorn 03_fastapi_basics:app --reload")
    print("文档地址: http://localhost:8000/docs")

except ImportError:
    print("FastAPI 未安装，运行: pip install fastapi uvicorn pydantic")
    print()
    print("代码展示了 FastAPI 的核心概念：")
    print("1. 路由装饰器 @app.get/post/put/delete")
    print("2. Pydantic 模型做数据验证")
    print("3. Path/Query 参数")
    print("4. HTTPException 错误处理")
    print("5. 依赖注入（Depends）")

# ============================================================
# 练习
# ============================================================
# 1. 添加一个 /users/{user_id}/posts 路由，返回该用户的所有帖子
# 2. 给 create_user 添加邮箱唯一性验证
# 3. 添加一个 /stats 路由，返回用户总数、平均年龄等统计信息
