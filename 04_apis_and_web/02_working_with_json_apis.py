# 处理 JSON API 数据
# Vibecoding 关联：AI API 的请求和响应都是 JSON，
# 精通 JSON 数据处理 = 精通 AI 工具调用

import json
from typing import Any, Optional

# ============================================================
# 1. 理解 AI API 的请求格式（以 Anthropic Claude 为例）
# ============================================================

# 这是调用 Claude API 的请求体结构
claude_request = {
    "model": "claude-3-sonnet-20240229",
    "max_tokens": 1024,
    "system": "你是一个有帮助的 Python 老师",
    "messages": [
        {
            "role": "user",
            "content": "什么是装饰器？"
        }
    ]
}

# 这是 Claude API 返回的响应结构
claude_response = {
    "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
    "type": "message",
    "role": "assistant",
    "content": [
        {
            "type": "text",
            "text": "装饰器是 Python 中一种特殊的语法..."
        }
    ],
    "model": "claude-3-sonnet-20240229",
    "stop_reason": "end_turn",
    "usage": {
        "input_tokens": 25,
        "output_tokens": 200
    }
}

# 提取关键信息
def extract_text(response: dict) -> str:
    """从 Claude API 响应中提取文本"""
    content = response.get("content", [])
    text_blocks = [block["text"] for block in content if block["type"] == "text"]
    return "\n".join(text_blocks)

def get_usage(response: dict) -> dict:
    """获取 token 用量"""
    return response.get("usage", {})

text = extract_text(claude_response)
usage = get_usage(claude_response)
print(f"回复: {text[:50]}...")
print(f"用量: 输入 {usage.get('input_tokens')} tokens, 输出 {usage.get('output_tokens')} tokens")

# ============================================================
# 2. 构建 API 请求（动态组装消息）
# ============================================================

class MessageBuilder:
    """构建 AI API 消息列表"""

    def __init__(self, system_prompt: str = ""):
        self.system_prompt = system_prompt
        self.messages = []

    def add_user(self, content: str) -> "MessageBuilder":
        self.messages.append({"role": "user", "content": content})
        return self  # 支持链式调用

    def add_assistant(self, content: str) -> "MessageBuilder":
        self.messages.append({"role": "assistant", "content": content})
        return self

    def build(self, model: str = "claude-3-sonnet-20240229", max_tokens: int = 1024) -> dict:
        request = {
            "model": model,
            "max_tokens": max_tokens,
            "messages": self.messages
        }
        if self.system_prompt:
            request["system"] = self.system_prompt
        return request

    def to_json(self) -> str:
        return json.dumps(self.build(), ensure_ascii=False, indent=2)

# 链式构建
request = (
    MessageBuilder(system_prompt="你是一个 Python 专家")
    .add_user("什么是列表推导式？")
    .add_assistant("列表推导式是一种简洁的语法...")
    .add_user("能举个例子吗？")
    .build()
)

print("\n构建的请求:")
print(json.dumps(request, ensure_ascii=False, indent=2))

# ============================================================
# 3. 深层嵌套 JSON 的安全访问
# ============================================================

def safe_get(data: Any, *keys, default=None) -> Any:
    """
    安全地访问嵌套 dict/list
    用法: safe_get(data, "user", "profile", "avatar", default="no-avatar.png")
    """
    current = data
    for key in keys:
        if isinstance(current, dict):
            current = current.get(key)
        elif isinstance(current, list) and isinstance(key, int):
            current = current[key] if 0 <= key < len(current) else None
        else:
            return default
        if current is None:
            return default
    return current if current is not None else default

# 复杂 API 响应
complex_response = {
    "data": {
        "users": [
            {"id": 1, "profile": {"name": "Alice", "avatar": "alice.png"}},
            {"id": 2, "profile": {"name": "Bob"}},  # 没有 avatar
        ]
    },
    "meta": {"total": 2}
}

print(safe_get(complex_response, "data", "users", 0, "profile", "name"))    # Alice
print(safe_get(complex_response, "data", "users", 1, "profile", "avatar", default="default.png"))  # default.png
print(safe_get(complex_response, "data", "nonexistent", default="无"))      # 无
print(safe_get(complex_response, "meta", "total"))                          # 2

# ============================================================
# 4. JSON Schema 验证（AI 生成代码经常包含）
# ============================================================

def validate_message(message: dict) -> tuple[bool, str]:
    """验证消息格式是否正确"""
    required_fields = {"role", "content"}
    valid_roles = {"user", "assistant", "system"}

    missing = required_fields - set(message.keys())
    if missing:
        return False, f"缺少必填字段: {missing}"

    if message["role"] not in valid_roles:
        return False, f"无效的 role: {message['role']}，必须是 {valid_roles}"

    if not isinstance(message["content"], str):
        return False, "content 必须是字符串"

    if not message["content"].strip():
        return False, "content 不能为空"

    return True, "OK"

test_messages = [
    {"role": "user", "content": "你好"},
    {"role": "invalid_role", "content": "测试"},
    {"content": "缺少 role"},
    {"role": "user", "content": ""},
]

for msg in test_messages:
    valid, reason = validate_message(msg)
    print(f"  {'✓' if valid else '✗'} {msg} → {reason}")

# ============================================================
# 5. 批量处理 API 数据
# ============================================================

# 模拟多轮对话的历史记录
chat_history = [
    {"role": "user", "content": "Python 和 JavaScript 哪个好学？", "timestamp": "10:00"},
    {"role": "assistant", "content": "这取决于你的目标...", "timestamp": "10:01"},
    {"role": "user", "content": "我想做 web 开发", "timestamp": "10:02"},
    {"role": "assistant", "content": "那 JavaScript 是必须学的...", "timestamp": "10:03"},
    {"role": "user", "content": "那 Python 用来做什么好？", "timestamp": "10:04"},
]

# 只保留 API 需要的字段（去掉 timestamp）
api_messages = [
    {k: v for k, v in msg.items() if k != "timestamp"}
    for msg in chat_history
]

# 截断历史（避免 token 超限，只保留最近 N 轮）
def truncate_history(messages: list, max_rounds: int = 3) -> list:
    """保留最近 max_rounds 轮对话"""
    # 一轮 = user + assistant
    max_messages = max_rounds * 2
    if len(messages) <= max_messages:
        return messages
    return messages[-max_messages:]

recent = truncate_history(api_messages, max_rounds=2)
print(f"\n截断后保留 {len(recent)} 条消息")

# 计算 token 估算（粗略估算：1 token ≈ 4 字符）
def estimate_tokens(messages: list) -> int:
    total_chars = sum(len(m.get("content", "")) for m in messages)
    return total_chars // 4

print(f"估算 token 数: {estimate_tokens(api_messages)}")

# ============================================================
# 练习
# ============================================================
# 1. 写一个函数，接收 Claude API 的完整响应，提取文本、停止原因、token 用量
# 2. 扩展 MessageBuilder，支持多模态内容（图片 + 文字混合）
# 3. 写一个函数，自动截断对话历史，使其 token 估算不超过指定限制
