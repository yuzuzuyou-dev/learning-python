# 流程控制：if / for / while
# Vibecoding 关联：这是代码的骨架，AI 生成的逻辑全靠这些，
# 能快速读懂条件分支和循环是基本功

# ============================================================
# 1. if / elif / else
# ============================================================

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"

print(f"成绩 {score} 对应等级 {grade}")

# 单行条件表达式（三元运算符，AI 爱用）
status = "成年人" if score >= 60 else "未成年"
print(status)

# 常见判断模式
api_response = {"status": "success", "data": [1, 2, 3]}

# 检查 key 是否存在
if "data" in api_response:
    print("有数据:", api_response["data"])

# 检查列表是否为空（AI 常用）
items = []
if not items:  # 空列表是 falsy
    print("列表为空")

# 检查多个条件
is_logged_in = True
has_permission = False

if is_logged_in and has_permission:
    print("可以访问")
elif is_logged_in and not has_permission:
    print("已登录但无权限")
else:
    print("请先登录")

# ============================================================
# 2. for 循环
# ============================================================

# 遍历列表
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# range() 数字循环
for i in range(5):       # 0, 1, 2, 3, 4
    print(i, end=" ")
print()

for i in range(1, 6):    # 1, 2, 3, 4, 5
    print(i, end=" ")
print()

for i in range(0, 10, 2):  # 0, 2, 4, 6, 8（步长为 2）
    print(i, end=" ")
print()

# enumerate()：同时获取索引和值（AI 常用）
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# 遍历字典（AI 处理 API 响应时常用）
config = {"model": "claude-3", "temperature": 0.7, "max_tokens": 1000}

for key, value in config.items():
    print(f"{key} = {value}")

# zip()：同时遍历多个列表
names = ["Alice", "Bob", "Charlie"]
scores = [90, 85, 92]

for name, score in zip(names, scores):
    print(f"{name}: {score}")

# ============================================================
# 3. while 循环
# ============================================================

# 基本 while
count = 0
while count < 3:
    print(f"第 {count + 1} 次")
    count += 1

# 带 break 的循环（AI 写重试逻辑时常用）
import random

max_retries = 3
retry_count = 0

while retry_count < max_retries:
    # 模拟一个可能失败的操作
    success = random.random() > 0.5  # 50% 成功概率
    retry_count += 1

    if success:
        print(f"第 {retry_count} 次尝试成功")
        break
    else:
        print(f"第 {retry_count} 次失败，重试...")
else:
    # while 的 else：循环正常结束（没有 break）才执行
    print("所有重试均失败")

# ============================================================
# 4. continue 和 break
# ============================================================

# continue：跳过本次循环
print("\n只打印奇数：")
for i in range(10):
    if i % 2 == 0:
        continue  # 偶数跳过
    print(i, end=" ")
print()

# break：提前退出循环
print("\n找到第一个负数后停止：")
numbers = [3, 7, -2, 8, -5, 1]
for num in numbers:
    if num < 0:
        print(f"找到负数: {num}")
        break
    print(f"正数: {num}")

# ============================================================
# 5. 真实场景：处理 API 响应列表
# ============================================================

# 模拟 AI API 返回的消息列表
messages = [
    {"role": "user", "content": "你好"},
    {"role": "assistant", "content": "你好！有什么可以帮你？"},
    {"role": "user", "content": "Python 怎么学？"},
    {"role": "assistant", "content": "建议从基础开始..."},
]

print("\n对话历史：")
for msg in messages:
    role = "你" if msg["role"] == "user" else "AI"
    print(f"  [{role}]: {msg['content']}")

# 只获取用户消息
user_messages = [msg["content"] for msg in messages if msg["role"] == "user"]
print("\n用户发送了：", user_messages)

# ============================================================
# 练习
# ============================================================
# 1. 写一个循环，打印 1 到 100 中所有能被 3 整除但不能被 5 整除的数
# 2. 遍历一个字典列表（每个 dict 有 name 和 score），打印出 score > 80 的人名
# 3. 用 while 循环实现：让用户输入数字，累加，直到输入 0 为止，打印总和
