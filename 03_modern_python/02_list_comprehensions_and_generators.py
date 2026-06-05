# 列表推导式、字典推导式、生成器
# Vibecoding 关联：AI 生成的 Python 代码大量使用这些语法，
# 一旦看懂就会发现它们又简洁又强大

# ============================================================
# 1. 列表推导式（List Comprehension）
# ============================================================

# 基本格式：[表达式 for 变量 in 可迭代对象]

# 普通写法
squares_old = []
for x in range(1, 6):
    squares_old.append(x ** 2)

# 列表推导式写法（AI 的标准写法）
squares = [x ** 2 for x in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

# 带条件过滤：[表达式 for 变量 in 可迭代对象 if 条件]
evens = [x for x in range(20) if x % 2 == 0]
print(evens)

# 字符串处理
names = ["  alice  ", "BOB", "charlie  "]
clean_names = [name.strip().capitalize() for name in names]
print(clean_names)  # ['Alice', 'Bob', 'Charlie']

# 嵌套（不要写太深，超过两层就不可读了）
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)  # [[1,2,3],[2,4,6],[3,6,9]]

# ============================================================
# 2. 字典推导式（Dict Comprehension）
# ============================================================

# 基本格式：{key表达式: value表达式 for 变量 in 可迭代对象}

# 列表转字典
users = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}, {"id": 3, "name": "Charlie"}]

# 以 id 为 key，构建快速查找字典
users_by_id = {u["id"]: u for u in users}
print(users_by_id[2])  # {"id": 2, "name": "Bob"}

# 以名字为 key，id 为 value
name_to_id = {u["name"]: u["id"] for u in users}
print(name_to_id)

# 统计字符出现次数
text = "hello world"
char_count = {char: text.count(char) for char in set(text) if char != " "}
print(char_count)

# ============================================================
# 3. 集合推导式（Set Comprehension）
# ============================================================

words = ["apple", "banana", "apple", "cherry", "banana", "date"]
unique_words = {word for word in words}
print(unique_words)  # 去重

lengths = {len(word) for word in words}
print(sorted(lengths))

# ============================================================
# 4. 生成器表达式（Generator Expression）
# ============================================================

# 和列表推导式类似，但用 () 而不是 []
# 区别：列表一次性生成所有元素；生成器是懒计算，按需产生

# 列表（立即占用内存）
sum_of_squares_list = sum([x**2 for x in range(1000000)])

# 生成器（内存友好，推荐用于大数据）
sum_of_squares_gen = sum(x**2 for x in range(1000000))

print(f"结果相同: {sum_of_squares_list == sum_of_squares_gen}")

# 生成器对象
gen = (x**2 for x in range(5))
print(next(gen))  # 0
print(next(gen))  # 1
print(list(gen))  # [4, 9, 16]（剩余的）

# ============================================================
# 5. 生成器函数（yield）
# ============================================================

def number_generator(start, end):
    """生成 start 到 end 的数，懒计算"""
    current = start
    while current <= end:
        yield current  # yield 暂停函数，返回一个值
        current += 1

gen = number_generator(1, 5)
for num in gen:
    print(num, end=" ")
print()

# 实际应用：逐块处理大文件
def read_in_chunks(file_path, chunk_size=1024):
    """分块读取大文件，避免一次性加载到内存"""
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            yield chunk

# 模拟处理 AI 流式响应
def stream_response(full_text: str):
    """模拟 AI API 的流式输出"""
    words = full_text.split()
    for word in words:
        yield word + " "

print("流式输出：", end="")
for token in stream_response("这是一段流式生成的回复文本"):
    print(token, end="", flush=True)
print()

# ============================================================
# 6. 实际场景：处理 API 数据
# ============================================================

# 模拟 API 返回的数据
api_data = {
    "users": [
        {"id": 1, "name": "Alice", "role": "admin", "score": 95, "active": True},
        {"id": 2, "name": "Bob", "role": "user", "score": 72, "active": False},
        {"id": 3, "name": "Charlie", "role": "user", "score": 88, "active": True},
        {"id": 4, "name": "Diana", "role": "admin", "score": 91, "active": True},
        {"id": 5, "name": "Eve", "role": "user", "score": 65, "active": True},
    ]
}

users = api_data["users"]

# 活跃用户的名字列表
active_names = [u["name"] for u in users if u["active"]]
print("活跃用户:", active_names)

# 用户 id → name 映射（方便快速查找）
id_to_name = {u["id"]: u["name"] for u in users}
print("id=3 的用户:", id_to_name[3])

# 管理员的平均分
admin_scores = [u["score"] for u in users if u["role"] == "admin"]
avg = sum(admin_scores) / len(admin_scores) if admin_scores else 0
print(f"管理员平均分: {avg:.1f}")

# 按分数分组
high_scorers = [u["name"] for u in users if u["score"] >= 90]
low_scorers = [u["name"] for u in users if u["score"] < 75]
print("高分:", high_scorers)
print("低分:", low_scorers)

# ============================================================
# 练习
# ============================================================
# 1. 给定 [1, -2, 3, -4, 5, -6]，用列表推导式取绝对值并只保留大于 2 的
# 2. 给定一个字符串列表，用字典推导式创建 {word: len(word)} 的映射
# 3. 写一个生成器函数，生成斐波那契数列（每次 yield 一个数）
# 4. 用生成器表达式计算一个大列表的所有元素平方和（不用存中间结果）
