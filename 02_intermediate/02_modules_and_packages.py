# 模块与包
# Vibecoding 关联：理解 import 是读懂 AI 生成项目结构的第一步，
# AI 经常安排你安装包、导入模块，你要能看懂这些代码

# ============================================================
# 1. 导入标准库模块
# ============================================================

# 导入整个模块
import os
import sys
import json
import math
import random
import datetime

# 只导入需要的部分（更常见，更清晰）
from os import path
from datetime import datetime as dt, timedelta
from math import sqrt, pi

# ============================================================
# 2. 常用标准库速览
# ============================================================

# --- os：操作系统相关 ---
print("当前目录:", os.getcwd())
print("目录下的文件:", os.listdir("."))
home = os.path.expanduser("~")
print("用户主目录:", home)

# 路径拼接（跨平台安全方式）
config_path = os.path.join(home, ".config", "myapp", "settings.json")
print("配置文件路径:", config_path)

# 环境变量（读取 API Key 必用）
api_key = os.environ.get("OPENAI_API_KEY", "未设置")
print(f"API Key: {api_key}")

# --- json：JSON 序列化和反序列化 ---
data = {"name": "Alice", "scores": [90, 85, 92], "active": True}

# Python dict → JSON 字符串
json_str = json.dumps(data, ensure_ascii=False, indent=2)
print("\nJSON 字符串:")
print(json_str)

# JSON 字符串 → Python dict
parsed = json.loads(json_str)
print("解析后:", parsed["name"])

# --- datetime：日期时间 ---
now = dt.now()
print(f"\n当前时间: {now}")
print(f"格式化: {now.strftime('%Y-%m-%d %H:%M:%S')}")

tomorrow = now + timedelta(days=1)
print(f"明天: {tomorrow.strftime('%Y-%m-%d')}")

# --- random：随机 ---
print(f"\n随机整数 1-10: {random.randint(1, 10)}")
print(f"随机选择: {random.choice(['红', '绿', '蓝'])}")

items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(f"打乱后: {items}")

# --- math ---
print(f"\nsqrt(16) = {sqrt(16)}")
print(f"pi = {pi:.4f}")
print(f"ceil(4.1) = {math.ceil(4.1)}")
print(f"floor(4.9) = {math.floor(4.9)}")

# ============================================================
# 3. 理解项目里的 import（AI 生成项目时的常见模式）
# ============================================================

# AI 生成的项目顶部通常长这样：
#
# from pathlib import Path          # 现代路径处理
# from typing import Optional, List # 类型标注
# from dataclasses import dataclass  # 数据类
# import logging                     # 日志
#
# 第三方库（需要 pip install）：
# import requests                    # HTTP 请求
# from fastapi import FastAPI        # Web 框架
# from pydantic import BaseModel     # 数据验证
# from dotenv import load_dotenv     # 读取 .env 文件

# ============================================================
# 4. pathlib：现代路径处理（AI 现在偏好用这个）
# ============================================================

from pathlib import Path

# 创建路径对象
current_dir = Path(".")
home_dir = Path.home()

print(f"\n当前目录: {current_dir.absolute()}")
print(f"主目录: {home_dir}")

# 路径操作
config_file = home_dir / ".config" / "myapp" / "config.json"
print(f"配置文件: {config_file}")

# 检查路径
print(f"当前目录存在: {current_dir.exists()}")
print(f"是否是目录: {current_dir.is_dir()}")

# 遍历目录（比 os.listdir 更方便）
for f in Path(".").iterdir():
    if f.is_file():
        print(f"  文件: {f.name}")

# ============================================================
# 5. typing：类型标注（AI 现在默认用）
# ============================================================

from typing import Optional, List, Dict, Union, Any

# Optional[str] 等于 str | None，表示可以是字符串或 None
def find_user(user_id: int) -> Optional[Dict]:
    users = {1: {"name": "Alice"}, 2: {"name": "Bob"}}
    return users.get(user_id)  # 找不到返回 None

result = find_user(1)
if result:
    print(f"\n找到用户: {result['name']}")

# List[str] 表示字符串列表
def get_tags(text: str) -> List[str]:
    return text.lower().split()

# Dict[str, Any] 表示键是字符串，值是任意类型的字典
def process_config(config: Dict[str, Any]) -> None:
    for key, value in config.items():
        print(f"  {key}: {value} ({type(value).__name__})")

# ============================================================
# 6. dataclasses：替代简单类的现代方式（AI 很爱用）
# ============================================================

from dataclasses import dataclass, field

@dataclass
class ChatMessage:
    role: str
    content: str
    timestamp: str = field(default_factory=lambda: dt.now().isoformat())

    def to_dict(self) -> Dict[str, str]:
        return {"role": self.role, "content": self.content}

# 比手写类简洁很多
msg = ChatMessage(role="user", content="你好")
print(f"\n{msg}")
print(f"时间: {msg.timestamp}")

# ============================================================
# 练习
# ============================================================
# 1. 用 os 模块读取一个环境变量，不存在时给默认值
# 2. 用 json 模块把一个 dict 写入文件，再读取出来
# 3. 用 pathlib 列出当前目录下所有 .py 文件
# 4. 用 dataclass 创建一个 User 类，包含 name、email、age 字段
