# 装饰器（Decorators）
# Vibecoding 关联：FastAPI 的路由、权限验证、缓存、日志记录
# 全部用装饰器实现，你必须能认出 @something 在干什么

import time
import functools
from typing import Callable, Any

# ============================================================
# 1. 装饰器的本质（先理解原理）
# ============================================================

# 装饰器就是：接收一个函数，返回一个增强版函数

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__} 之前")
        result = func(*args, **kwargs)
        print(f"调用 {func.__name__} 之后")
        return result
    return wrapper

# 使用装饰器的两种等价写法：

# 写法一：手动调用
def say_hello():
    print("Hello!")

say_hello = my_decorator(say_hello)  # 手动包装
say_hello()

# 写法二：@ 语法糖（就是上面的简写，完全等价）
@my_decorator
def say_bye():
    print("Bye!")

say_bye()

# ============================================================
# 2. 实用装饰器：计时
# ============================================================

def timer(func):
    @functools.wraps(func)  # 保留原函数的名字和文档
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} 耗时 {elapsed:.4f} 秒")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "完成"

result = slow_function()

# ============================================================
# 3. 实用装饰器：重试
# ============================================================

def retry(max_attempts: int = 3, delay: float = 1.0):
    """带参数的装饰器工厂"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"第 {attempt} 次尝试失败: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay * attempt)  # 指数退避
            raise last_exception
        return wrapper
    return decorator

import random

@retry(max_attempts=3, delay=0.1)
def flaky_api_call():
    if random.random() < 0.7:  # 70% 概率失败
        raise ConnectionError("网络错误")
    return {"data": "成功"}

try:
    result = flaky_api_call()
    print(f"结果: {result}")
except ConnectionError:
    print("所有重试均失败")

# ============================================================
# 4. 实用装饰器：缓存（memorize）
# ============================================================

def cache(func):
    """简单的内存缓存"""
    memo = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]
    return wrapper

@cache
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# 没有缓存会非常慢，有缓存瞬间完成
print(fibonacci(35))

# Python 内置了更强大的缓存
from functools import lru_cache

@lru_cache(maxsize=128)
def fib(n: int) -> int:
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

# ============================================================
# 5. FastAPI 风格的装饰器（认识即可，后面章节会用）
# ============================================================

# FastAPI 的路由就是装饰器，你会经常看到这种代码：
#
# @app.get("/users/{user_id}")
# async def get_user(user_id: int):
#     return {"user_id": user_id}
#
# @app.post("/users")
# async def create_user(user: UserModel):
#     return {"id": 1, "name": user.name}
#
# 这里 @app.get("/users/{user_id}") 就是带参数的装饰器
# 等价于：get_user = app.get("/users/{user_id}")(get_user)

# 简化版模拟
class SimpleRouter:
    def __init__(self):
        self.routes = {}

    def get(self, path: str):
        def decorator(func):
            self.routes[("GET", path)] = func
            return func
        return decorator

    def post(self, path: str):
        def decorator(func):
            self.routes[("POST", path)] = func
            return func
        return decorator

app = SimpleRouter()

@app.get("/hello")
def hello():
    return {"message": "Hello!"}

@app.get("/users")
def list_users():
    return {"users": ["Alice", "Bob"]}

# 模拟请求
handler = app.routes.get(("GET", "/hello"))
if handler:
    print(handler())

# ============================================================
# 6. @property 装饰器（类中常用）
# ============================================================

class Temperature:
    def __init__(self, celsius: float):
        self._celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        if value < -273.15:
            raise ValueError("温度不能低于绝对零度")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9/5 + 32

t = Temperature(100)
print(f"{t.celsius}°C = {t.fahrenheit}°F")
t.celsius = 0
print(f"{t.celsius}°C = {t.fahrenheit}°F")

# ============================================================
# 练习
# ============================================================
# 1. 写一个 @log_calls 装饰器，打印函数被调用时的参数和返回值
# 2. 写一个 @validate_positive 装饰器，如果第一个参数是负数就抛出 ValueError
# 3. 用 @lru_cache 优化一个递归函数（比如计算阶乘）
