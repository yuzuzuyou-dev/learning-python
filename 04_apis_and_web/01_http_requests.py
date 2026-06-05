# HTTP 请求
# Vibecoding 关联：几乎所有 AI 生成的项目都需要调用 API，
# requests 和 httpx 是最常用的 HTTP 库，必须熟悉

# 需要安装：pip install requests httpx

# ============================================================
# 1. requests 基础（同步，最常用）
# ============================================================

try:
    import requests

    # GET 请求
    response = requests.get("https://httpbin.org/get", timeout=10)

    print(f"状态码: {response.status_code}")
    print(f"响应头: {dict(list(response.headers.items())[:3])}")
    print(f"响应体: {response.json()}")

    # 检查请求是否成功
    if response.status_code == 200:
        print("请求成功")
    elif response.status_code == 404:
        print("资源不存在")
    elif response.status_code == 401:
        print("未认证")
    elif response.status_code == 429:
        print("速率限制，需要等待")

    # 简便方法：raise_for_status() 如果不是 2xx 就抛出异常
    try:
        response.raise_for_status()
    except requests.HTTPError as e:
        print(f"HTTP 错误: {e}")

except ImportError:
    print("请先安装: pip install requests")

# ============================================================
# 2. 带参数的 GET 请求
# ============================================================

try:
    import requests

    # URL 参数
    params = {
        "q": "python tutorial",
        "page": 1,
        "per_page": 10
    }

    response = requests.get(
        "https://httpbin.org/get",
        params=params,
        timeout=10
    )
    # 实际 URL 会变成：https://httpbin.org/get?q=python+tutorial&page=1&per_page=10
    print(f"请求 URL: {response.url}")

except ImportError:
    pass

# ============================================================
# 3. POST 请求（调用 AI API 时最常用）
# ============================================================

try:
    import requests

    # 发送 JSON 数据
    payload = {
        "model": "claude-3-sonnet-20240229",
        "max_tokens": 100,
        "messages": [
            {"role": "user", "content": "用一句话解释 Python"}
        ]
    }

    headers = {
        "Content-Type": "application/json",
        "x-api-key": "your-api-key-here",  # 真实使用时从环境变量读取
        "anthropic-version": "2023-06-01"
    }

    # 注意：这个请求会因为 API key 无效而失败，仅展示格式
    # response = requests.post(
    #     "https://api.anthropic.com/v1/messages",
    #     json=payload,  # 自动设置 Content-Type: application/json
    #     headers=headers,
    #     timeout=30
    # )

    print("POST 请求格式示例:")
    print(f"  URL: https://api.anthropic.com/v1/messages")
    print(f"  payload: {payload}")

except ImportError:
    pass

# ============================================================
# 4. Session（复用连接，多次请求时更高效）
# ============================================================

try:
    import requests

    # Session 会复用 TCP 连接，并自动携带 cookies 和 headers
    with requests.Session() as session:
        # 设置全局 headers（比如 API key）
        session.headers.update({
            "Authorization": "Bearer your-token",
            "User-Agent": "MyApp/1.0"
        })

        # 所有请求都会带上这些 headers
        r1 = session.get("https://httpbin.org/headers", timeout=10)
        r2 = session.get("https://httpbin.org/get", timeout=10)
        print("Session 请求完成")

except ImportError:
    pass

# ============================================================
# 5. 错误处理完整版
# ============================================================

try:
    import requests

    def safe_get(url: str, **kwargs) -> dict | None:
        """带完整错误处理的 GET 请求"""
        try:
            response = requests.get(url, timeout=10, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.Timeout:
            print(f"请求超时: {url}")
        except requests.ConnectionError:
            print(f"连接失败: {url}")
        except requests.HTTPError as e:
            print(f"HTTP 错误 {e.response.status_code}: {url}")
        except requests.JSONDecodeError:
            print(f"响应不是 JSON 格式: {url}")
        return None

    result = safe_get("https://httpbin.org/json")
    if result:
        print("成功获取数据:", list(result.keys())[:3])

except ImportError:
    pass

# ============================================================
# 6. httpx（现代替代，支持异步）
# ============================================================

try:
    import httpx

    # 同步用法（和 requests 几乎一样）
    with httpx.Client(timeout=10) as client:
        response = client.get("https://httpbin.org/json")
        print(f"httpx 状态码: {response.status_code}")

    # 异步用法（FastAPI 等场景中使用）
    import asyncio

    async def async_request():
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get("https://httpbin.org/get")
            return response.json()

    # result = asyncio.run(async_request())

except ImportError:
    print("请安装: pip install httpx")

# ============================================================
# 7. 实际项目模板：API 客户端类
# ============================================================

import os
from typing import Optional

class SimpleAPIClient:
    """可复用的 API 客户端模板，AI 生成项目时常见这种结构"""

    def __init__(self, base_url: str, api_key: Optional[str] = None):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key or os.environ.get("API_KEY", "")
        self.session = None

    def _get_headers(self) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def get(self, endpoint: str, params: dict = None) -> dict:
        try:
            import requests
            response = requests.get(
                f"{self.base_url}/{endpoint.lstrip('/')}",
                params=params,
                headers=self._get_headers(),
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"GET 请求失败: {e}")
            return {}

    def post(self, endpoint: str, data: dict) -> dict:
        try:
            import requests
            response = requests.post(
                f"{self.base_url}/{endpoint.lstrip('/')}",
                json=data,
                headers=self._get_headers(),
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"POST 请求失败: {e}")
            return {}

# 使用示例
client = SimpleAPIClient("https://httpbin.org")
result = client.get("/json")
print("API 客户端结果:", type(result))

# ============================================================
# 练习
# ============================================================
# 1. 用 requests 调用一个公开 API（如 https://httpbin.org/json），打印响应
# 2. 写一个函数，发送 POST 请求，处理各种可能的错误
# 3. 完善 SimpleAPIClient，添加重试逻辑（失败时最多重试 3 次）
