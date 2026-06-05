# 数据结构：list / dict / set / tuple
# Vibecoding 关联：这四种结构是 Python 的基石，
# AI 生成的几乎所有代码都在操作这些结构，特别是 list 和 dict

# ============================================================
# 1. List（列表）—— 最常用的结构
# ============================================================

# 创建
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, None, 3.14]  # 可以混合类型（但不推荐）

# 访问
print(fruits[0])    # apple（正向索引）
print(fruits[-1])   # cherry（反向索引）
print(fruits[1:3])  # ['banana', 'cherry']（切片）

# 修改
fruits[0] = "mango"
print(fruits)

# 常用方法
fruits.append("orange")      # 末尾添加
fruits.insert(1, "grape")    # 在指定位置插入
fruits.remove("banana")      # 删除第一个匹配项
popped = fruits.pop()        # 弹出并返回最后一个元素
print(f"弹出了: {popped}")
print(f"剩余: {fruits}")

# 列表信息
print(len(fruits))           # 长度
print("mango" in fruits)     # 是否包含某元素
print(fruits.index("mango")) # 找元素的位置

# 排序
nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.sort()                  # 原地排序
print(nums)

sorted_nums = sorted(nums, reverse=True)  # 返回新列表，不改变原列表
print(sorted_nums)

# 列表推导式（AI 最爱，后面有专门章节，先认识）
squares = [x**2 for x in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(even_squares)  # [4, 16, 36, 64, 100]

# ============================================================
# 2. Dict（字典）—— Vibecoding 必须精通
# ============================================================

# AI API 的请求和响应几乎全是 dict（JSON 格式）
# 理解 dict 操作就是理解如何处理 API 数据

user = {
    "id": 1,
    "name": "Alice",
    "email": "alice@example.com",
    "age": 25,
    "is_active": True
}

# 访问
print(user["name"])               # Alice（key 不存在会报错）
print(user.get("name"))           # Alice
print(user.get("phone", "无"))    # 无（key 不存在返回默认值，不报错）

# 修改和添加
user["age"] = 26
user["phone"] = "138-0000-0000"  # 添加新 key

# 删除
del user["phone"]
removed = user.pop("is_active", None)  # 弹出（key 不存在时返回 None）

# 遍历
for key in user:              # 遍历 key
    print(key)

for value in user.values():   # 遍历 value
    print(value)

for key, value in user.items():  # 遍历键值对
    print(f"{key}: {value}")

# 检查 key 是否存在
if "email" in user:
    print("有邮箱")

# 合并字典（Python 3.9+ 的语法，AI 现在常用）
defaults = {"timeout": 30, "retries": 3, "language": "zh"}
overrides = {"timeout": 60, "model": "claude-3"}
config = {**defaults, **overrides}  # overrides 会覆盖 defaults 的同名 key
print(config)

# 嵌套字典（API 响应经常是嵌套结构）
api_response = {
    "status": "success",
    "data": {
        "user": {
            "id": 123,
            "name": "Bob"
        },
        "items": [1, 2, 3]
    },
    "meta": {
        "total": 3,
        "page": 1
    }
}

# 访问嵌套数据
user_name = api_response["data"]["user"]["name"]
print(user_name)

# 安全访问嵌套（防止 KeyError）
name = api_response.get("data", {}).get("user", {}).get("name", "未知")
print(name)

# ============================================================
# 3. Tuple（元组）—— 不可变的列表
# ============================================================

# 创建后不能修改
point = (10, 20)
rgb = (255, 128, 0)

x, y = point  # 解包（AI 代码里常见）
print(f"x={x}, y={y}")

# 函数返回多个值就是返回 tuple
def get_bounds():
    return 0, 100  # 实际上是 (0, 100)

min_val, max_val = get_bounds()

# ============================================================
# 4. Set（集合）—— 去重和集合运算
# ============================================================

tags_a = {"python", "coding", "ai"}
tags_b = {"ai", "machine-learning", "python"}

print(tags_a | tags_b)  # 并集
print(tags_a & tags_b)  # 交集：{"python", "ai"}
print(tags_a - tags_b)  # 差集：{"coding"}

# 去重（实际用途）
numbers_with_dups = [1, 2, 2, 3, 3, 3, 4]
unique_numbers = list(set(numbers_with_dups))
print(unique_numbers)  # [1, 2, 3, 4]（顺序可能不同）

# ============================================================
# 5. 真实场景：处理 API 返回的数据
# ============================================================

# 模拟 API 返回的用户列表
api_users = [
    {"id": 1, "name": "Alice", "role": "admin", "score": 95},
    {"id": 2, "name": "Bob", "role": "user", "score": 72},
    {"id": 3, "name": "Charlie", "role": "user", "score": 88},
    {"id": 4, "name": "Diana", "role": "admin", "score": 91},
]

# 1. 获取所有用户名
names = [u["name"] for u in api_users]
print("所有用户:", names)

# 2. 筛选管理员
admins = [u for u in api_users if u["role"] == "admin"]
print("管理员:", [a["name"] for a in admins])

# 3. 按 score 降序排列
sorted_users = sorted(api_users, key=lambda u: u["score"], reverse=True)
print("排名:", [(u["name"], u["score"]) for u in sorted_users])

# 4. 转成以 id 为 key 的字典（方便快速查找）
users_by_id = {u["id"]: u for u in api_users}
print("查找 id=3:", users_by_id[3]["name"])

# 5. 计算平均分
avg_score = sum(u["score"] for u in api_users) / len(api_users)
print(f"平均分: {avg_score:.1f}")

# ============================================================
# 练习
# ============================================================
# 1. 给定一个数字列表，用列表推导式返回所有偶数的平方
# 2. 给定两个 dict，合并它们（后者的值优先）
# 3. 给定一个字符串列表，返回长度大于 4 的字符串，并去重
# 4. 模拟一个购物车：dict 结构 {商品名: 数量}，实现添加、删除、计算总数
