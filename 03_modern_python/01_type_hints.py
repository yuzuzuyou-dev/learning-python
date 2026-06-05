# 类型标注（Type Hints）
# Vibecoding 关联：现代 AI 生成的 Python 代码几乎全带类型标注，
# 理解这些标注能帮你更快读懂代码的意图，也能给 AI 更精准的指令

from typing import Optional, List, Dict, Tuple, Union, Any, Callable
from typing import TypeVar, Generic
from dataclasses import dataclass

# ============================================================
# 1. 基本类型标注
# ============================================================

# 变量标注（可选，主要用于文档和 IDE 提示）
name: str = "Alice"
age: int = 25
score: float = 9.8
is_active: bool = True
data: None = None

# 函数标注（最常见的用法）
def greet(name: str, times: int = 1) -> str:
    return f"你好，{name}！" * times

result: str = greet("Bob", 2)
print(result)

# ============================================================
# 2. 容器类型
# ============================================================

# Python 3.9+ 可以直接用 list[str]，不用 from typing import List
# 但为了兼容性，AI 可能还是用 List

def process_names(names: List[str]) -> List[str]:
    return [name.upper() for name in names]

def get_config() -> Dict[str, Any]:
    return {"model": "claude-3", "temp": 0.7}

def get_range(start: int, end: int) -> Tuple[int, int]:
    return start, end

# Python 3.10+ 新语法（AI 越来越常用）
def new_style(names: list[str], config: dict[str, int]) -> list[int]:
    return [len(name) for name in names]

# ============================================================
# 3. Optional（可以是 None）
# ============================================================

# Optional[str] 等价于 str | None
def find_user(user_id: int) -> Optional[Dict[str, Any]]:
    users = {1: {"name": "Alice"}, 2: {"name": "Bob"}}
    return users.get(user_id)  # 找不到返回 None

user = find_user(1)
if user:
    print(user["name"])

# Python 3.10+ 语法（更简洁）
def find_user_modern(user_id: int) -> Dict[str, Any] | None:
    return None

# ============================================================
# 4. Union（多种可能的类型）
# ============================================================

# 接受 int 或 str 的函数
def process_id(user_id: Union[int, str]) -> str:
    return str(user_id)

# 3.10+ 写法
def process_id_modern(user_id: int | str) -> str:
    return str(user_id)

# ============================================================
# 5. Callable（函数类型）
# ============================================================

# Callable[[参数类型列表], 返回类型]
def apply_transform(value: int, transform: Callable[[int], int]) -> int:
    return transform(value)

result = apply_transform(5, lambda x: x * 2)
print(result)  # 10

# 接受任意函数
def run_with_logging(func: Callable, *args, **kwargs) -> Any:
    print(f"调用 {func.__name__}")
    result = func(*args, **kwargs)
    print(f"结果: {result}")
    return result

run_with_logging(sum, [1, 2, 3, 4, 5])

# ============================================================
# 6. dataclass with type hints（AI 最爱的数据模型写法）
# ============================================================

from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Message:
    role: str
    content: str
    created_at: datetime = field(default_factory=datetime.now)
    tokens: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "role": self.role,
            "content": self.content,
        }

@dataclass
class ChatSession:
    session_id: str
    messages: List[Message] = field(default_factory=list)
    model: str = "claude-3-sonnet"
    total_tokens: int = 0

    def add_message(self, role: str, content: str) -> Message:
        msg = Message(role=role, content=content)
        self.messages.append(msg)
        return msg

    def get_api_messages(self) -> List[Dict[str, str]]:
        return [msg.to_dict() for msg in self.messages]

# 使用
session = ChatSession(session_id="sess_001")
session.add_message("user", "你好")
session.add_message("assistant", "你好！有什么可以帮你？")
print(session)
print("API 格式:", session.get_api_messages())

# ============================================================
# 7. TypeVar 和泛型（AI 写通用工具函数时常用）
# ============================================================

T = TypeVar("T")

def first_item(items: List[T]) -> Optional[T]:
    """获取列表第一个元素，空列表返回 None"""
    return items[0] if items else None

print(first_item([1, 2, 3]))        # 1（int 类型）
print(first_item(["a", "b"]))      # "a"（str 类型）
print(first_item([]))               # None

# ============================================================
# 8. 类型标注的实用价值
# ============================================================

# 有了类型标注，可以用 mypy 检查类型错误
# 运行：mypy your_file.py
#
# 也让 AI 更容易理解你的代码意图：
# "这个函数接收一个 Message 列表，返回 Optional[str]"
# 比 "这个函数处理消息" 精确得多

# ============================================================
# 练习
# ============================================================
# 1. 给这个函数加上完整的类型标注：
#    def process(data, transform, default):
#        try: return transform(data)
#        except: return default
#
# 2. 用 dataclass 创建一个 APIConfig 类：
#    包含 base_url(str)、api_key(str)、model(str)、
#    max_tokens(int, 默认 1000)、temperature(float, 默认 0.7)
#
# 3. 写一个泛型函数 safe_get，接收 dict 和 key，返回 Optional[T]
