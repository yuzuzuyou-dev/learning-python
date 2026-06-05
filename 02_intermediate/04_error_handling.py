# 错误处理
# Vibecoding 关联：AI 生成的代码不一定完美，调试能力是 vibecoding 的核心技能。
# 理解异常类型、学会用 try/except、知道怎么打日志，能让你快速定位问题

# ============================================================
# 1. 基本异常类型（先认识这些，见到不慌）
# ============================================================

# KeyError：访问不存在的 dict key
try:
    d = {"name": "Alice"}
    print(d["age"])  # age 不存在
except KeyError as e:
    print(f"KeyError: {e}")  # KeyError: 'age'

# IndexError：列表索引越界
try:
    lst = [1, 2, 3]
    print(lst[10])
except IndexError as e:
    print(f"IndexError: {e}")

# TypeError：类型不匹配的操作
try:
    result = "hello" + 42  # 字符串不能直接加数字
except TypeError as e:
    print(f"TypeError: {e}")

# ValueError：值的格式不对
try:
    num = int("abc")  # 不是数字格式的字符串
except ValueError as e:
    print(f"ValueError: {e}")

# AttributeError：访问不存在的属性或方法
try:
    none_val = None
    none_val.strip()  # None 没有 strip 方法
except AttributeError as e:
    print(f"AttributeError: {e}")

# FileNotFoundError：文件不存在
try:
    with open("不存在的文件.txt") as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")

# ============================================================
# 2. try / except / else / finally 完整结构
# ============================================================

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("错误：除数不能为 0")
        return None
    except TypeError as e:
        print(f"错误：类型不对 - {e}")
        return None
    else:
        # 没有异常时执行
        print(f"{a} / {b} = {result}")
        return result
    finally:
        # 无论是否有异常都会执行（常用于清理资源）
        print("计算结束")

safe_divide(10, 2)
safe_divide(10, 0)
safe_divide("a", 2)

# ============================================================
# 3. 捕获多种异常 + 重新抛出
# ============================================================

import json

def parse_config(text: str) -> dict:
    try:
        config = json.loads(text)
        if not isinstance(config, dict):
            raise ValueError("配置必须是 JSON 对象，不能是数组或其他类型")
        return config
    except json.JSONDecodeError as e:
        print(f"JSON 格式错误（第 {e.lineno} 行）: {e.msg}")
        return {}
    except ValueError as e:
        print(f"配置验证失败: {e}")
        return {}

print(parse_config('{"model": "gpt-4"}'))
print(parse_config('invalid json{'))
print(parse_config('[1, 2, 3]'))

# ============================================================
# 4. 自定义异常（AI 生成的库代码常用）
# ============================================================

class APIError(Exception):
    """API 调用相关错误"""
    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.status_code = status_code

class RateLimitError(APIError):
    """超过速率限制"""
    pass

class AuthError(APIError):
    """认证失败"""
    pass

def simulate_api_call(endpoint: str, api_key: str):
    if not api_key:
        raise AuthError("API Key 不能为空", status_code=401)
    if endpoint == "/rate-limited":
        raise RateLimitError("请求太频繁，请稍后重试", status_code=429)
    return {"data": "success"}

# 使用自定义异常
for key, ep in [("", "/users"), ("valid-key", "/rate-limited"), ("valid-key", "/users")]:
    try:
        result = simulate_api_call(ep, key)
        print(f"成功: {result}")
    except RateLimitError as e:
        print(f"限流 ({e.status_code}): {e}")
    except AuthError as e:
        print(f"认证失败 ({e.status_code}): {e}")
    except APIError as e:
        print(f"API 错误: {e}")

# ============================================================
# 5. 日志（logging）—— 比 print 更专业
# ============================================================

import logging

# 基本配置
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S"
)

logger = logging.getLogger("my_app")

# 不同级别的日志
logger.debug("调试信息：变量值 x=42")      # 开发时用
logger.info("应用启动，监听端口 8000")     # 正常流程
logger.warning("配置文件未找到，使用默认值") # 警告但不影响运行
logger.error("数据库连接失败")             # 错误
logger.critical("内存溢出，程序即将崩溃")  # 严重错误

# ============================================================
# 6. 调试技巧：读懂 Traceback
# ============================================================

# 当 AI 代码报错时，Traceback 是你的路线图
# 示例 Traceback（注释形式）：
#
# Traceback (most recent call last):    ← 从这里开始读
#   File "main.py", line 15, in main    ← 调用链，最后一个是出错的地方
#     result = process_data(data)
#   File "main.py", line 8, in process_data
#     return data["key"]["value"]       ← 出错的代码行
# KeyError: 'key'                       ← 错误类型和原因（重点！）
#
# 读 Traceback 的策略：
# 1. 先看最后一行：告诉你什么类型的错误和原因
# 2. 看倒数第二个文件位置：出错的实际代码
# 3. 向上看调用链：理解是怎么走到这里的

def demonstrate_traceback():
    data = {"users": [{"name": "Alice"}]}
    # 这行会报错：KeyError: 'admins'
    try:
        admins = data["admins"]
    except KeyError:
        print("提示：data 没有 'admins' 这个 key")
        print("可用的 key 有：", list(data.keys()))

demonstrate_traceback()

# ============================================================
# 练习
# ============================================================
# 1. 写一个函数，安全地从 dict 中获取嵌套的值，
#    比如 safe_get(data, "user.profile.name")，不存在时返回 None
# 2. 写一个函数，读取 JSON 文件，如果文件不存在或格式错误都要优雅处理
# 3. 给上面的 APIClient 类加入错误处理：网络超时、认证失败、速率限制
