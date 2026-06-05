# 异步编程：async / await
# Vibecoding 关联：现代 AI API 客户端、FastAPI、爬虫都用异步，
# 你必须能读懂 async def 和 await，知道什么时候该用异步

import asyncio
import time
from typing import List

# ============================================================
# 1. 为什么需要异步？
# ============================================================

# 同步（阻塞）：每次等一个完成才做下一个
def sync_fetch(url: str) -> str:
    print(f"开始获取 {url}")
    time.sleep(1)  # 模拟网络请求耗时 1 秒
    print(f"完成获取 {url}")
    return f"来自 {url} 的数据"

# 串行调用：总共需要 3 秒
start = time.time()
sync_fetch("url1")
sync_fetch("url2")
sync_fetch("url3")
print(f"同步总耗时: {time.time() - start:.1f}s\n")

# ============================================================
# 2. 异步基础
# ============================================================

async def async_fetch(url: str) -> str:
    print(f"  开始获取 {url}")
    await asyncio.sleep(1)  # 模拟异步 I/O（不阻塞其他任务）
    print(f"  完成获取 {url}")
    return f"来自 {url} 的数据"

# 并发执行：总共只需要约 1 秒
async def fetch_all_concurrent():
    start = time.time()
    results = await asyncio.gather(
        async_fetch("url1"),
        async_fetch("url2"),
        async_fetch("url3"),
    )
    print(f"异步并发总耗时: {time.time() - start:.1f}s")
    return results

results = asyncio.run(fetch_all_concurrent())
print(f"获取到 {len(results)} 个结果\n")

# ============================================================
# 3. async/await 语法规则
# ============================================================

# 规则：
# 1. async def 定义协程函数
# 2. await 只能在 async def 内部使用
# 3. await 后面跟"可等待对象"（协程、Task、Future）
# 4. asyncio.run() 运行顶层协程（程序入口）
# 5. 在协程里调用协程，必须用 await

async def main():
    # 顺序执行（等待每个完成再做下一个）
    result1 = await async_fetch("sequential-1")
    result2 = await async_fetch("sequential-2")

    # 并发执行（同时发起，等所有完成）
    results = await asyncio.gather(
        async_fetch("concurrent-1"),
        async_fetch("concurrent-2"),
    )

    return results

# ============================================================
# 4. 异步上下文管理器（AI 生成的异步代码经常用）
# ============================================================

class AsyncDBConnection:
    """模拟异步数据库连接"""

    async def __aenter__(self):
        print("连接数据库...")
        await asyncio.sleep(0.1)
        return self

    async def __aexit__(self, *args):
        print("关闭数据库连接")
        await asyncio.sleep(0.05)

    async def query(self, sql: str) -> List[dict]:
        await asyncio.sleep(0.1)  # 模拟查询耗时
        return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]

async def database_example():
    async with AsyncDBConnection() as db:
        users = await db.query("SELECT * FROM users")
        print(f"查询到 {len(users)} 个用户")
        for user in users:
            print(f"  {user}")

asyncio.run(database_example())

# ============================================================
# 5. 异步迭代器（流式 AI 响应）
# ============================================================

async def stream_ai_response(prompt: str):
    """模拟 AI API 流式响应"""
    tokens = ["这", "是", "一", "段", "流", "式", "输", "出", "的", "文", "本"]
    for token in tokens:
        await asyncio.sleep(0.05)
        yield token

async def print_stream():
    print("AI 回复：", end="", flush=True)
    async for token in stream_ai_response("你好"):
        print(token, end="", flush=True)
    print()  # 换行

asyncio.run(print_stream())

# ============================================================
# 6. 真实场景：调用 AI API（同步 vs 异步）
# ============================================================

# 同步版本（简单场景）
# import anthropic
# client = anthropic.Anthropic(api_key="...")
# response = client.messages.create(
#     model="claude-3-sonnet",
#     max_tokens=1024,
#     messages=[{"role": "user", "content": "你好"}]
# )
# print(response.content[0].text)

# 异步版本（高并发场景：同时处理多个用户请求）
# import anthropic
# client = anthropic.AsyncAnthropic(api_key="...")
#
# async def get_ai_response(question: str) -> str:
#     response = await client.messages.create(
#         model="claude-3-sonnet",
#         max_tokens=1024,
#         messages=[{"role": "user", "content": question}]
#     )
#     return response.content[0].text
#
# async def process_multiple_questions(questions: List[str]) -> List[str]:
#     # 并发处理所有问题，而不是一个一个等
#     responses = await asyncio.gather(*[get_ai_response(q) for q in questions])
#     return responses

# ============================================================
# 7. 什么时候用异步？
# ============================================================

# ✅ 适合用异步：
# - 调用外部 API（AI API、第三方服务）
# - 数据库查询
# - 文件 I/O（大文件）
# - Web 服务器处理多个并发请求

# ❌ 不适合用异步：
# - CPU 密集型计算（加密、图像处理）→ 用多进程
# - 简单脚本（一个请求、不需要并发）

print("\n常见场景判断:")
print("调用 AI API 同时处理多用户 → 用 async")
print("批量下载文件 → 用 async")
print("数学计算 → 不需要 async")
print("简单命令行工具 → 不需要 async")

# ============================================================
# 练习
# ============================================================
# 1. 写一个异步函数，并发获取 5 个 URL（用 asyncio.sleep 模拟），
#    打印每个的耗时，最后打印总耗时
# 2. 写一个异步上下文管理器，模拟"获取-使用-释放"资源的流程
# 3. 把一个同步函数改成异步版本：
#    def process_items(items): return [expensive_op(item) for item in items]
