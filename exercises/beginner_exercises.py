# 入门练习题
# 每道题都有提示，尝试自己写，或者让 AI 帮你写然后你来读懂

# ============================================================
# 练习 1：字符串操作
# ============================================================
# 给定一个句子，统计其中每个单词出现的次数
# 输入："the quick brown fox jumps over the lazy dog the"
# 期望输出：{"the": 3, "quick": 1, "brown": 1, ...}

def word_count(sentence: str) -> dict:
    # 提示：split() 分词，dict 计数
    # 你的代码：
    pass

# 测试
sentence = "the quick brown fox jumps over the lazy dog the"
result = word_count(sentence)
# print(result)  # 取消注释测试

# ============================================================
# 练习 2：列表操作
# ============================================================
# 给定一个成绩列表，返回：最高分、最低分、平均分、及格人数（>=60）
# 输入：[85, 92, 78, 45, 63, 91, 55, 88]
# 期望输出：{"max": 92, "min": 45, "avg": 74.6, "passed": 6}

def analyze_scores(scores: list) -> dict:
    # 提示：max(), min(), sum(), len(), 列表推导式
    pass

scores = [85, 92, 78, 45, 63, 91, 55, 88]
# print(analyze_scores(scores))

# ============================================================
# 练习 3：字典操作
# ============================================================
# 给定用户列表，按角色分组
# 输入：[{"name": "Alice", "role": "admin"}, {"name": "Bob", "role": "user"}, ...]
# 期望输出：{"admin": ["Alice", "Diana"], "user": ["Bob", "Charlie", "Eve"]}

def group_by_role(users: list) -> dict:
    # 提示：遍历列表，用 dict 按 role 分组
    pass

users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "user"},
    {"name": "Diana", "role": "admin"},
    {"name": "Eve", "role": "user"},
]
# print(group_by_role(users))

# ============================================================
# 练习 4：文件操作
# ============================================================
# 写一个简单的 key-value 存储：可以 set/get/delete，持久化到 JSON 文件

class SimpleStorage:
    def __init__(self, file_path: str = "storage.json"):
        self.file_path = file_path
        # 提示：初始化时尝试加载现有文件，不存在则创建空 dict

    def set(self, key: str, value) -> None:
        # 读取 → 修改 → 写回
        pass

    def get(self, key: str, default=None):
        # 读取文件，返回对应 key 的值
        pass

    def delete(self, key: str) -> bool:
        # 返回是否成功删除
        pass

    def all(self) -> dict:
        # 返回所有键值对
        pass

# 测试
# storage = SimpleStorage("test_storage.json")
# storage.set("name", "Alice")
# storage.set("age", 25)
# print(storage.get("name"))  # Alice
# print(storage.all())

# ============================================================
# 练习 5：类与继承
# ============================================================
# 创建一个简单的"通知系统"
# 基类 Notifier，子类 EmailNotifier 和 SMSNotifier
# 都有 send(message) 方法，但实现不同（可以只打印，模拟发送）

class Notifier:
    def send(self, message: str) -> bool:
        raise NotImplementedError

class EmailNotifier(Notifier):
    def __init__(self, email: str):
        self.email = email

    def send(self, message: str) -> bool:
        # 模拟发邮件
        pass

class SMSNotifier(Notifier):
    def __init__(self, phone: str):
        self.phone = phone

    def send(self, message: str) -> bool:
        # 模拟发短信
        pass

# 测试
# notifiers = [EmailNotifier("alice@example.com"), SMSNotifier("138-0000")]
# for n in notifiers:
#     n.send("系统通知：您的订单已发货")

# ============================================================
# 练习 6：错误处理
# ============================================================
# 写一个安全的 JSON 解析函数，处理各种可能的错误

def safe_parse_json(text: str, default=None):
    """
    安全解析 JSON 字符串
    - 无效 JSON 返回 default
    - 空字符串返回 default
    - 成功则返回解析结果
    """
    pass

# 测试
import json
# print(safe_parse_json('{"key": "value"}'))     # {'key': 'value'}
# print(safe_parse_json('invalid json'))          # None
# print(safe_parse_json(''))                      # None
# print(safe_parse_json('null'))                  # None（JSON null 转 Python None）
# print(safe_parse_json('{}', default={}))        # {}
