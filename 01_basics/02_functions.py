# 函数
# Vibecoding 关联：AI 生成的代码几乎全是函数，
# 理解参数、返回值、默认值、关键字参数是读懂 AI 代码的关键

# ============================================================
# 1. 基本函数
# ============================================================

def greet(name):
    """最简单的函数：接收一个参数，打印问候"""
    print(f"你好，{name}！")

greet("Alice")
greet("Bob")

# ============================================================
# 2. 返回值
# ============================================================

def add(a, b):
    return a + b

result = add(3, 5)
print(result)  # 8

# 返回多个值（Python 特性，AI 经常用）
def get_user_info():
    name = "Alice"
    age = 25
    return name, age  # 实际上返回的是 tuple

user_name, user_age = get_user_info()  # 解包
print(f"{user_name} 今年 {user_age} 岁")

# ============================================================
# 3. 默认参数（AI 代码里超级常见）
# ============================================================

def create_message(text, role="user", language="zh"):
    return {
        "role": role,
        "content": text,
        "language": language
    }

# 只传必填参数，其余用默认值
msg1 = create_message("你好")
print(msg1)  # {'role': 'user', 'content': '你好', 'language': 'zh'}

# 指定特定参数
msg2 = create_message("Hello", role="assistant", language="en")
print(msg2)

# ============================================================
# 4. *args 和 **kwargs（AI 代码里经常见，要认识）
# ============================================================

# *args：接收任意数量的位置参数，变成 tuple
def sum_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(sum_all(1, 2, 3))        # 6
print(sum_all(1, 2, 3, 4, 5))  # 15

# **kwargs：接收任意数量的关键字参数，变成 dict
def print_config(**settings):
    for key, value in settings.items():
        print(f"  {key}: {value}")

print_config(model="gpt-4", temperature=0.7, max_tokens=1000)

# 实际场景：AI 生成的 API 调用包装函数
def call_api(endpoint, **options):
    print(f"调用 {endpoint}")
    print(f"参数：{options}")

call_api("/chat", model="claude-3", stream=True, temperature=0.5)

# ============================================================
# 5. 类型标注（现代 Python，AI 现在默认加这个）
# ============================================================

def calculate_bmi(weight: float, height: float) -> float:
    """
    计算 BMI 指数
    weight: 体重（公斤）
    height: 身高（米）
    """
    return weight / (height ** 2)

bmi = calculate_bmi(70, 1.75)
print(f"BMI: {bmi:.1f}")  # :.1f 表示保留 1 位小数

# ============================================================
# 6. Lambda 函数（匿名函数，AI 爱用在排序和过滤里）
# ============================================================

# 普通函数
def double(x):
    return x * 2

# 等价的 lambda
double_lambda = lambda x: x * 2

print(double(5))         # 10
print(double_lambda(5))  # 10

# Lambda 的典型使用场景：排序
users = [
    {"name": "Charlie", "age": 30},
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
]

# 按 age 排序
sorted_users = sorted(users, key=lambda u: u["age"])
print(sorted_users)

# ============================================================
# 7. 函数作为参数（高阶函数，AI 生成回调时常用）
# ============================================================

def process_items(items, transform_func):
    """对列表中每个元素应用变换函数"""
    return [transform_func(item) for item in items]

numbers = [1, 2, 3, 4, 5]
doubled = process_items(numbers, lambda x: x * 2)
print(doubled)  # [2, 4, 6, 8, 10]

# ============================================================
# 练习
# ============================================================
# 1. 写一个函数，接收名字和问候语（默认"你好"），返回完整问候字符串
# 2. 写一个函数，接收任意数量的字符串，返回它们拼接后的结果
# 3. 写一个函数，接收一个列表和一个过滤函数，返回满足条件的元素列表
#    比如：filter_items([1,2,3,4,5], lambda x: x > 3) 返回 [4, 5]
