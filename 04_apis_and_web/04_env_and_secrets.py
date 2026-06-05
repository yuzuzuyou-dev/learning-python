# 环境变量与密钥管理
# Vibecoding 关联：AI API Key、数据库密码等敏感信息绝不能写死在代码里，
# 这是最重要的安全习惯，AI 生成的代码也需要你来正确配置

import os
from pathlib import Path

# ============================================================
# 1. 为什么不能把密钥写在代码里？
# ============================================================

# ❌ 永远不要这样做
BAD_PRACTICE = {
    "api_key": "sk-ant-api03-xxxxxxxxxxxxx",  # 会被 git 提交，泄露风险极高
    "db_password": "my-secret-password",
}

# ✅ 正确做法：从环境变量读取
GOOD_PRACTICE = {
    "api_key": os.environ.get("ANTHROPIC_API_KEY"),
    "db_password": os.environ.get("DB_PASSWORD"),
}

# ============================================================
# 2. 读取环境变量
# ============================================================

# 基本读取（不存在时返回 None）
api_key = os.environ.get("ANTHROPIC_API_KEY")

# 带默认值
model = os.environ.get("DEFAULT_MODEL", "claude-3-sonnet-20240229")
max_tokens = int(os.environ.get("MAX_TOKENS", "1024"))
debug_mode = os.environ.get("DEBUG", "false").lower() == "true"

print(f"模型: {model}")
print(f"最大 tokens: {max_tokens}")
print(f"调试模式: {debug_mode}")

# 必填环境变量（不存在就报错）
def require_env(key: str) -> str:
    value = os.environ.get(key)
    if not value:
        raise EnvironmentError(
            f"必须设置环境变量 {key}。\n"
            f"方法：export {key}=your-value-here"
        )
    return value

# 使用方式（真实项目中）
try:
    api_key = require_env("ANTHROPIC_API_KEY")
except EnvironmentError as e:
    print(f"[提示] {e}")

# ============================================================
# 3. .env 文件（开发环境必备）
# ============================================================

# .env 文件格式（保存在项目根目录，加入 .gitignore）：
#
# ANTHROPIC_API_KEY=sk-ant-api03-xxxxx
# OPENAI_API_KEY=sk-xxxxx
# DATABASE_URL=postgresql://user:pass@localhost/dbname
# DEBUG=true
# DEFAULT_MODEL=claude-3-sonnet-20240229
# MAX_TOKENS=2048

# 创建示例 .env 文件
env_example_content = """# AI API Keys（不要提交真实 key！）
ANTHROPIC_API_KEY=your-anthropic-api-key-here
OPENAI_API_KEY=your-openai-api-key-here

# 应用配置
DEFAULT_MODEL=claude-3-sonnet-20240229
MAX_TOKENS=2048
DEBUG=false

# 数据库（如果用到）
DATABASE_URL=sqlite:///./app.db
"""

# 创建 .env.example 文件（这个可以提交，作为模板）
with open(".env.example", "w") as f:
    f.write(env_example_content)
print("已创建 .env.example 文件")

# 创建 .gitignore（确保真实 .env 不被提交）
gitignore_content = """# 环境变量（绝对不能提交！）
.env
.env.local
.env.production

# Python
__pycache__/
*.pyc
*.pyo
.venv/
venv/

# IDE
.vscode/
.idea/
"""

with open(".gitignore", "w") as f:
    f.write(gitignore_content)
print("已创建 .gitignore 文件")

# ============================================================
# 4. python-dotenv（加载 .env 文件）
# ============================================================

try:
    from dotenv import load_dotenv

    # 加载 .env 文件中的变量
    load_dotenv()  # 默认加载当前目录的 .env

    # 现在可以用 os.environ.get 读取了
    api_key = os.environ.get("ANTHROPIC_API_KEY", "未设置")
    print(f"API Key（来自 .env）: {api_key[:10]}..." if len(api_key) > 10 else f"API Key: {api_key}")

except ImportError:
    print("提示：安装 python-dotenv 来加载 .env 文件：pip install python-dotenv")

# ============================================================
# 5. 配置管理类（AI 生成的项目常用模式）
# ============================================================

from dataclasses import dataclass, field

@dataclass
class AppConfig:
    """集中管理所有配置"""
    anthropic_api_key: str = field(default_factory=lambda: os.environ.get("ANTHROPIC_API_KEY", ""))
    openai_api_key: str = field(default_factory=lambda: os.environ.get("OPENAI_API_KEY", ""))
    default_model: str = field(default_factory=lambda: os.environ.get("DEFAULT_MODEL", "claude-3-sonnet-20240229"))
    max_tokens: int = field(default_factory=lambda: int(os.environ.get("MAX_TOKENS", "1024")))
    debug: bool = field(default_factory=lambda: os.environ.get("DEBUG", "false").lower() == "true")
    database_url: str = field(default_factory=lambda: os.environ.get("DATABASE_URL", "sqlite:///./app.db"))

    def validate(self):
        """验证必填配置"""
        errors = []
        if not self.anthropic_api_key:
            errors.append("ANTHROPIC_API_KEY 未设置")
        if errors:
            raise ValueError("配置错误：\n" + "\n".join(f"  - {e}" for e in errors))

    def is_production(self) -> bool:
        return not self.debug

# 使用（程序启动时初始化一次）
config = AppConfig()
print(f"\n配置:")
print(f"  模型: {config.default_model}")
print(f"  调试: {config.debug}")
print(f"  API Key 已设置: {bool(config.anthropic_api_key)}")

# ============================================================
# 6. 使用 AI API 的完整模板
# ============================================================

COMPLETE_TEMPLATE = '''
# app.py - 使用 Claude API 的完整示例

import os
from dotenv import load_dotenv
import anthropic

load_dotenv()  # 加载 .env 文件

# 初始化客户端
client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

def chat(user_message: str) -> str:
    response = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    return response.content[0].text

# 主程序
if __name__ == "__main__":
    reply = chat("你好！")
    print(reply)
'''

print("\n完整 AI API 使用模板：")
print(COMPLETE_TEMPLATE)

# 清理测试文件
import os
for f in [".env.example", ".gitignore"]:
    if Path(f).exists():
        os.remove(f)

# ============================================================
# 练习
# ============================================================
# 1. 创建一个 .env 文件，添加你自己的 API Key
# 2. 写一个脚本，从 .env 加载配置并打印（不打印真实 key，打印 "已设置/未设置"）
# 3. 完善 AppConfig，添加字段验证（比如 model 必须是合法的模型名）
