# 变量与数据类型
# Vibecoding 关联：AI 生成的代码里到处是变量和类型转换，
# 你必须一眼能认出"这是个字符串"、"这是个数字"、"这是 True/False"

# ============================================================
# 1. 基本类型
# ============================================================

name = "Alice"          # str 字符串
age = 25                # int 整数
height = 1.75           # float 浮点数
is_active = True        # bool 布尔值
nothing = None          # NoneType 空值（很常见！AI 经常用 None 表示"没有值"）

print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(nothing))    # <class 'NoneType'>

# ============================================================
# 2. 字符串操作（AI 代码里最常见的操作之一）
# ============================================================

greeting = "Hello, World!"

# 索引和切片
print(greeting[0])       # H
print(greeting[-1])      # !
print(greeting[0:5])     # Hello
print(greeting[:5])      # Hello（省略起点默认从 0 开始）
print(greeting[7:])      # World!（省略终点默认到末尾）

# 常用方法
print(greeting.lower())          # hello, world!
print(greeting.upper())          # HELLO, WORLD!
print(greeting.replace("World", "Python"))  # Hello, Python!
print(greeting.split(", "))      # ['Hello', 'World!']
print("  spaces  ".strip())      # spaces（去掉两端空格）
print(greeting.startswith("Hello"))  # True

# f-string：AI 最爱用的字符串格式化方式
user = "Bob"
score = 95
message = f"用户 {user} 的得分是 {score} 分"
print(message)

# 多行字符串（AI 写 prompt 模板时常用）
prompt_template = """
你是一个助手。
用户的问题是：{question}
请用中文回答。
"""
print(prompt_template.format(question="Python 是什么？"))

# ============================================================
# 3. 数字操作
# ============================================================

a, b = 10, 3

print(a + b)    # 13
print(a - b)    # 7
print(a * b)    # 30
print(a / b)    # 3.333... （结果是 float）
print(a // b)   # 3  （整除，结果是 int）
print(a % b)    # 1  （取余）
print(a ** b)   # 1000（幂运算）

# 类型转换（AI 代码里频繁出现）
num_str = "42"
num = int(num_str)      # 字符串转整数
print(num + 1)          # 43

price = 9.99
print(str(price))       # "9.99" 数字转字符串
print(int(price))       # 9 浮点转整数（直接截断，不四舍五入）
print(round(price, 1))  # 10.0 四舍五入

# ============================================================
# 4. 变量命名规范（跟着 AI 生成的代码风格走）
# ============================================================

# Python 用 snake_case（下划线分隔）
user_name = "Alice"
api_key = "sk-xxx"
max_retry_count = 3
is_authenticated = False

# 常量用全大写（约定俗成，Python 没有真正的常量）
MAX_TOKENS = 4096
BASE_URL = "https://api.example.com"
DEFAULT_TIMEOUT = 30

# ============================================================
# 5. None 的判断（重要！AI 代码里很常见）
# ============================================================

result = None

# 正确的方式：用 is None
if result is None:
    print("没有返回值")

# 也可以利用 None 是 falsy 的特性
if not result:
    print("结果为空")

# ============================================================
# 练习
# ============================================================
# 1. 创建一个变量存你的名字，一个变量存你的年龄，用 f-string 打印出来
# 2. 把字符串 "  Hello Python  " 去掉空格并转成小写
# 3. 计算 2 的 10 次方
# 4. 把字符串 "123" 转成整数并加上 7，打印结果
