# 面向对象编程（OOP）：类与对象
# Vibecoding 关联：AI 生成的中大型项目几乎全用类来组织代码，
# 你需要能读懂类的定义，理解 self、__init__、继承等概念

# ============================================================
# 1. 最简单的类
# ============================================================

class Dog:
    def __init__(self, name, breed):
        # __init__ 是构造函数，创建对象时自动调用
        # self 指向对象自身，不是参数，是约定写法
        self.name = name    # 实例属性
        self.breed = breed

    def bark(self):
        print(f"{self.name} 说：汪！")

    def describe(self):
        return f"{self.name} 是一只 {self.breed}"

# 创建对象（实例）
dog1 = Dog("旺财", "柴犬")
dog2 = Dog("小白", "拉布拉多")

dog1.bark()
print(dog2.describe())
print(dog1.name)  # 访问属性

# ============================================================
# 2. 类属性 vs 实例属性
# ============================================================

class APIClient:
    # 类属性：所有实例共享
    base_url = "https://api.example.com"
    version = "v1"

    def __init__(self, api_key):
        # 实例属性：每个实例独有
        self.api_key = api_key
        self.request_count = 0

    def make_request(self, endpoint):
        self.request_count += 1
        url = f"{self.base_url}/{self.version}/{endpoint}"
        print(f"请求 #{self.request_count}: {url}")
        return {"status": "success"}

client = APIClient("sk-abc123")
client.make_request("users")
client.make_request("posts")
print(f"总请求数: {client.request_count}")

# ============================================================
# 3. 特殊方法（dunder methods）—— AI 代码里常见
# ============================================================

class Message:
    def __init__(self, role, content):
        self.role = role
        self.content = content

    def __str__(self):
        # 控制 print(obj) 时的输出
        return f"[{self.role}]: {self.content}"

    def __repr__(self):
        # 控制调试时的显示
        return f"Message(role='{self.role}', content='{self.content[:20]}...')"

    def __len__(self):
        # 让 len(obj) 有意义
        return len(self.content)

    def __eq__(self, other):
        # 定义 == 运算符
        return self.role == other.role and self.content == other.content

msg = Message("user", "你好，请帮我写一段 Python 代码")
print(msg)          # 调用 __str__
print(len(msg))     # 调用 __len__

# ============================================================
# 4. 继承
# ============================================================

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("子类必须实现 speak 方法")

    def __str__(self):
        return f"{self.__class__.__name__}({self.name})"

class Cat(Animal):
    def speak(self):
        return f"{self.name} 说：喵～"

class Duck(Animal):
    def speak(self):
        return f"{self.name} 说：嘎嘎！"

animals = [Cat("咪咪"), Duck("唐老鸭"), Cat("橘猫")]

for animal in animals:
    print(animal.speak())

# isinstance 检查（AI 代码里常用来判断类型）
print(isinstance(animals[0], Animal))  # True
print(isinstance(animals[0], Cat))     # True
print(isinstance(animals[0], Duck))    # False

# ============================================================
# 5. 真实场景：AI 对话管理器（vibecoding 实际会用到的类）
# ============================================================

class ConversationManager:
    """管理 AI 对话历史"""

    def __init__(self, system_prompt="你是一个有帮助的助手"):
        self.messages = []
        self.system_prompt = system_prompt

    def add_user_message(self, content):
        self.messages.append({"role": "user", "content": content})

    def add_assistant_message(self, content):
        self.messages.append({"role": "assistant", "content": content})

    def get_messages_for_api(self):
        """返回适合传给 API 的消息格式"""
        return [
            {"role": "system", "content": self.system_prompt}
        ] + self.messages

    def clear(self):
        self.messages = []

    @property
    def message_count(self):
        # @property 让方法可以像属性一样访问
        return len(self.messages)

    def __len__(self):
        return self.message_count

conv = ConversationManager(system_prompt="你是一个 Python 老师")
conv.add_user_message("什么是列表？")
conv.add_assistant_message("列表是 Python 中用于存储多个元素的有序集合...")
conv.add_user_message("能举个例子吗？")

print(f"消息数：{len(conv)}")
print("API 格式：")
for msg in conv.get_messages_for_api():
    print(f"  {msg['role']}: {msg['content'][:30]}...")

# ============================================================
# 练习
# ============================================================
# 1. 创建一个 Todo 类，有 title、done 属性，和 complete() 方法
# 2. 创建一个 TodoList 类，管理 Todo 列表，支持添加、完成、显示未完成项
# 3. 给 TodoList 加一个 __len__ 方法，返回未完成 todo 的数量
