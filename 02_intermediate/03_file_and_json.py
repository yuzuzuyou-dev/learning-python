# 文件读写与 JSON 处理
# Vibecoding 关联：配置文件、数据持久化、API 数据处理，
# 这些场景在 AI 生成的项目中极其常见

import json
import os
from pathlib import Path

# ============================================================
# 1. 读写文本文件
# ============================================================

# 写文件
with open("test_output.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")
    f.writelines(["第三行\n", "第四行\n"])

# with 语句会自动关闭文件，即使发生异常
# AI 生成的代码几乎总是用 with，不要用老式的 f = open() / f.close()

# 读文件
with open("test_output.txt", "r", encoding="utf-8") as f:
    content = f.read()  # 读取全部内容
    print("全部内容:")
    print(content)

# 按行读取
with open("test_output.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()  # 返回列表，每行是一个元素（含 \n）
    print("按行读取:", lines)

# 逐行处理（内存友好，大文件用这个）
with open("test_output.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"  行: {line.strip()}")  # strip() 去掉行尾的 \n

# 追加写入
with open("test_output.txt", "a", encoding="utf-8") as f:
    f.write("追加的第五行\n")

# 文件模式总结：
# "r"  - 读（默认）
# "w"  - 写（覆盖）
# "a"  - 追加
# "rb" - 二进制读
# "wb" - 二进制写

# ============================================================
# 2. JSON 文件操作（AI 生成的配置和数据存储）
# ============================================================

config = {
    "model": "claude-3-sonnet",
    "temperature": 0.7,
    "max_tokens": 2048,
    "system_prompt": "你是一个有帮助的 Python 老师",
    "features": {
        "streaming": True,
        "memory": False
    },
    "allowed_topics": ["python", "coding", "debugging"]
}

# 写 JSON 文件
with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

print("配置已保存到 config.json")

# 读 JSON 文件
with open("config.json", "r", encoding="utf-8") as f:
    loaded_config = json.load(f)

print(f"加载的模型: {loaded_config['model']}")
print(f"流式模式: {loaded_config['features']['streaming']}")

# 更新 JSON 文件
loaded_config["temperature"] = 0.9
with open("config.json", "w", encoding="utf-8") as f:
    json.dump(loaded_config, f, ensure_ascii=False, indent=2)

print("配置已更新")

# ============================================================
# 3. 安全地读取文件（处理文件不存在的情况）
# ============================================================

def load_config(config_path: str) -> dict:
    """安全加载配置文件，文件不存在时返回默认配置"""
    default_config = {
        "model": "claude-3-haiku",
        "temperature": 0.5,
        "max_tokens": 1000
    }

    path = Path(config_path)
    if not path.exists():
        print(f"配置文件 {config_path} 不存在，使用默认配置")
        return default_config

    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"配置文件格式错误: {e}，使用默认配置")
        return default_config

cfg = load_config("config.json")
cfg2 = load_config("nonexistent.json")

# ============================================================
# 4. 保存和加载对话历史（vibecoding 实际应用）
# ============================================================

HISTORY_FILE = "chat_history.json"

def save_conversation(messages: list, filename: str = HISTORY_FILE):
    """保存对话历史到文件"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)
    print(f"对话已保存（{len(messages)} 条消息）")

def load_conversation(filename: str = HISTORY_FILE) -> list:
    """从文件加载对话历史"""
    if not Path(filename).exists():
        return []
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

# 模拟对话
conversation = [
    {"role": "user", "content": "什么是 Python？"},
    {"role": "assistant", "content": "Python 是一种高级编程语言..."},
    {"role": "user", "content": "Python 能做什么？"},
]

save_conversation(conversation)
loaded = load_conversation()
print(f"加载了 {len(loaded)} 条消息")

# ============================================================
# 5. 处理 CSV 数据（AI 项目常用）
# ============================================================

import csv

# 写 CSV
data = [
    ["name", "score", "grade"],
    ["Alice", 95, "A"],
    ["Bob", 82, "B"],
    ["Charlie", 78, "C"],
]

with open("scores.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(data)

# 读 CSV
with open("scores.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)  # DictReader 把每行转成 dict
    for row in reader:
        print(f"  {row['name']}: {row['score']} ({row['grade']})")

# 清理测试文件
for test_file in ["test_output.txt", "config.json", "chat_history.json", "scores.csv"]:
    if Path(test_file).exists():
        os.remove(test_file)
print("\n测试文件已清理")

# ============================================================
# 练习
# ============================================================
# 1. 写一个函数，把任意 dict 保存成 JSON 文件，再写一个函数加载它
# 2. 写一个简单的"笔记本"：可以追加写入笔记，可以读取所有笔记
# 3. 读取一个 JSON 文件，修改其中某个字段的值，然后保存回去
