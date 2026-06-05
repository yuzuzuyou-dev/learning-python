# Vibecoding 实战挑战
# 这些练习模拟真实 vibecoding 场景：
# 读懂 AI 生成的代码、修复 bug、扩展功能

# ============================================================
# 挑战 1：读懂并解释代码
# ============================================================
# 下面是一段 AI 生成的代码，你的任务是：
# 1. 在每行关键代码旁边添加注释，解释它在做什么
# 2. 用一段话概括这个函数的功能

from typing import Optional, List, Dict, Any
import json
from datetime import datetime

def process_api_response(response: dict) -> Optional[dict]:
    if not response or response.get("status") != "success":
        return None

    data = response.get("data", {})
    users = data.get("users", [])

    result = {
        "total": len(users),
        "active_count": sum(1 for u in users if u.get("active", False)),
        "names": [u["name"] for u in users if "name" in u],
        "by_role": {},
    }

    for user in users:
        role = user.get("role", "unknown")
        result["by_role"].setdefault(role, []).append(user.get("name", "unnamed"))

    return result

# 测试数据
test_response = {
    "status": "success",
    "data": {
        "users": [
            {"name": "Alice", "role": "admin", "active": True},
            {"name": "Bob", "role": "user", "active": False},
            {"name": "Charlie", "role": "user", "active": True},
        ]
    }
}

result = process_api_response(test_response)
print("挑战 1 结果:", json.dumps(result, indent=2))

# ============================================================
# 挑战 2：修复 AI 生成的 bug
# ============================================================
# 下面这段代码有 3 个 bug，找出并修复它们
# 提示：运行代码看报什么错，逐个修复

def calculate_stats(data: List[Dict]) -> Dict:
    total = len(data)
    scores = [item["score"] for item in data]  # Bug 1 提示：不是所有 item 都有 score

    avg = sum(scores) / total  # Bug 2 提示：如果 scores 为空怎么办？

    result = {
        "total": total,
        "average": round(avg, 2),
        "highest": max(scores),  # Bug 3 提示：同上
        "lowest": min(scores),
    }

    return result

# 测试（包含没有 score 的数据）
test_data = [
    {"name": "Alice", "score": 90},
    {"name": "Bob"},  # 没有 score
    {"name": "Charlie", "score": 75},
    {"name": "Diana", "score": 88},
]

# 修复后这应该能正常运行并返回正确结果
try:
    stats = calculate_stats(test_data)
    print("\n挑战 2 - 统计:", stats)
except Exception as e:
    print(f"\n挑战 2 - 发现 bug: {e}")
    print("请修复 calculate_stats 函数")

# ============================================================
# 挑战 3：扩展 AI 生成的类
# ============================================================
# 这是一个基础的对话管理器，你需要扩展它：
# 1. 添加 save_to_file(filename) 方法
# 2. 添加 load_from_file(filename) 类方法
# 3. 添加 search(keyword) 方法，返回包含关键词的消息列表
# 4. 添加 estimate_tokens() 方法（简单估算：字符数 / 4）

class ConversationManager:
    def __init__(self, system_prompt: str = ""):
        self.messages: List[Dict] = []
        self.system_prompt = system_prompt
        self.created_at = datetime.now().isoformat()

    def add_message(self, role: str, content: str) -> None:
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })

    def get_api_messages(self) -> List[Dict]:
        result = []
        if self.system_prompt:
            result.append({"role": "system", "content": self.system_prompt})
        result.extend([{"role": m["role"], "content": m["content"]} for m in self.messages])
        return result

    def clear(self) -> None:
        self.messages = []

    # TODO: 实现以下方法

    def save_to_file(self, filename: str) -> None:
        """保存对话到 JSON 文件"""
        pass

    @classmethod
    def load_from_file(cls, filename: str) -> "ConversationManager":
        """从 JSON 文件加载对话"""
        pass

    def search(self, keyword: str) -> List[Dict]:
        """搜索包含关键词的消息"""
        pass

    def estimate_tokens(self) -> int:
        """估算 token 数（粗略：字符数 / 4）"""
        pass

# 测试
conv = ConversationManager(system_prompt="你是一个助手")
conv.add_message("user", "Python 里怎么读取文件？")
conv.add_message("assistant", "用 open() 函数配合 with 语句...")
conv.add_message("user", "能举个文件操作的例子吗？")
conv.add_message("assistant", "当然，这里是一个读取文本文件的例子...")

print(f"\n挑战 3 - 消息数: {len(conv.messages)}")
# conv.save_to_file("test_conv.json")
# loaded_conv = ConversationManager.load_from_file("test_conv.json")
# print(f"加载后消息数: {len(loaded_conv.messages)}")
# print(f"搜索'文件': {conv.search('文件')}")
# print(f"估算 tokens: {conv.estimate_tokens()}")

# ============================================================
# 挑战 4：重构 AI 生成的"一大坨"代码
# ============================================================
# 下面这个函数太长、太复杂，把它重构成多个小函数

def process_user_data_messy(raw_data):
    # 这是 AI 一次性生成的代码，功能正确但结构很差
    result = []
    for item in raw_data:
        if not isinstance(item, dict):
            continue
        user = {}
        if "firstName" in item and "lastName" in item:
            user["name"] = item["firstName"].strip() + " " + item["lastName"].strip()
        elif "name" in item:
            user["name"] = item["name"].strip()
        else:
            continue
        if "email" in item and "@" in item["email"]:
            user["email"] = item["email"].lower().strip()
        else:
            user["email"] = None
        if "age" in item:
            try:
                age = int(item["age"])
                if 0 <= age <= 150:
                    user["age"] = age
            except (ValueError, TypeError):
                pass
        user["active"] = bool(item.get("active", True))
        result.append(user)
    return result

# 测试数据
messy_data = [
    {"firstName": "  Alice  ", "lastName": "Smith", "email": "ALICE@example.com", "age": "25"},
    {"name": "Bob Jones", "email": "not-an-email", "age": 30},
    {"firstName": "Charlie", "lastName": "Brown", "age": "invalid", "active": False},
    "not a dict",
    {"name": "Diana"},
]

print("\n挑战 4 - 原始函数结果:")
print(process_user_data_messy(messy_data))

# 你的任务：把 process_user_data_messy 重构为：
# - extract_name(item) → Optional[str]
# - extract_email(item) → Optional[str]
# - extract_age(item) → Optional[int]
# - process_user_data(raw_data) → List[dict]（主函数，调用上面三个）

# ============================================================
# 挑战 5：理解并使用装饰器
# ============================================================
# 实现一个 @rate_limit(calls_per_second) 装饰器
# 要求：如果调用频率超过限制，等待适当的时间再执行

import time
import functools

def rate_limit(calls_per_second: float):
    """
    限速装饰器
    calls_per_second: 每秒最多调用次数
    """
    min_interval = 1.0 / calls_per_second

    def decorator(func):
        last_call_time = [0.0]  # 用列表是为了在 wrapper 内修改

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # TODO: 计算需要等待多久，然后执行函数
            pass

        return wrapper
    return decorator

# 测试
@rate_limit(calls_per_second=2)  # 每秒最多 2 次
def api_call(n):
    print(f"API 调用 #{n} at {time.time():.2f}")
    return n

# 如果实现正确，5 次调用应该约花 2 秒（前 2 次立即，后续每 0.5 秒一次）
# for i in range(5):
#     api_call(i)
