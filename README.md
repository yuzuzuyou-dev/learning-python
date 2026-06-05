# 🐍 Python for Vibecoding — 系统化学习路径

> **目标**：用最短路径掌握 Python，让你在用 AI（Claude、ChatGPT 等）写代码时更游刃有余。

---

## 什么是 Vibecoding？

Vibecoding = 你描述需求，AI 生成代码，你读懂、调试、改进它。
要做好这件事，你不需要从零手写所有代码，但你需要：

1. **读懂 AI 生成的 Python** — 知道每行在做什么
2. **给 AI 更精准的指令** — 用正确的术语描述你想要的
3. **发现 AI 犯的错** — 知道代码哪里不对劲
4. **接管和修改** — 能在 AI 代码基础上继续扩展

---

## 学习路径

### 第一阶段：读懂基础代码（1-2 周）
| 模块 | 文件 | 为什么重要 |
|------|------|-----------|
| 变量与类型 | `01_basics/01_variables_and_types.py` | AI 代码到处都是类型转换和字符串操作 |
| 函数 | `01_basics/02_functions.py` | 理解参数、返回值、默认值 |
| 流程控制 | `01_basics/03_control_flow.py` | if/for/while 是代码骨架 |
| 数据结构 | `01_basics/04_data_structures.py` | list/dict/set 是 AI 最爱用的结构 |

### 第二阶段：理解中级模式（2-3 周）
| 模块 | 文件 | 为什么重要 |
|------|------|-----------|
| 面向对象 | `02_intermediate/01_classes_and_oop.py` | AI 生成的项目几乎都用类 |
| 模块系统 | `02_intermediate/02_modules_and_packages.py` | 理解 import 和项目结构 |
| 文件与 JSON | `02_intermediate/03_file_and_json.py` | 配置文件、数据存储必备 |
| 错误处理 | `02_intermediate/04_error_handling.py` | 调试 AI 代码的核心技能 |

### 第三阶段：现代 Python 语法（1-2 周）
| 模块 | 文件 | 为什么重要 |
|------|------|-----------|
| 类型标注 | `03_modern_python/01_type_hints.py` | AI 现在默认生成带类型标注的代码 |
| 列表推导式 | `03_modern_python/02_list_comprehensions_and_generators.py` | AI 最爱写，你必须能读懂 |
| 装饰器 | `03_modern_python/03_decorators.py` | FastAPI/Flask 路由全靠装饰器 |
| 异步编程 | `03_modern_python/04_async_await.py` | 现代 API 服务的标配 |

### 第四阶段：API 与 Web（2-3 周）
| 模块 | 文件 | 为什么重要 |
|------|------|-----------|
| HTTP 请求 | `04_apis_and_web/01_http_requests.py` | 调用任何外部 API |
| JSON API | `04_apis_and_web/02_working_with_json_apis.py` | 处理 AI/第三方 API 返回的数据 |
| FastAPI 基础 | `04_apis_and_web/03_fastapi_basics.py` | 快速搭建后端服务 |
| 环境变量 | `04_apis_and_web/04_env_and_secrets.py` | 安全管理 API Key |

### 第五阶段：Vibecoding 实战模式
| 模块 | 文件 | 内容 |
|------|------|------|
| 项目结构 | `05_vibecoding_patterns/01_project_structure.py` | 看懂 AI 生成项目的文件布局 |
| 给 AI 上下文 | `05_vibecoding_patterns/02_prompting_with_context.py` | 提示词技巧 |
| 读 AI 代码 | `05_vibecoding_patterns/03_reading_ai_code.py` | 系统性阅读陌生代码的方法 |
| 项目创意 | `05_vibecoding_patterns/04_mini_project_ideas.md` | 可以用 AI 做的实际项目 |

---

## 怎么用这个仓库

1. **按顺序学习**：从 `01_basics` 开始，每个文件直接运行 `python 文件名.py`
2. **边跑边改**：每个文件都能直接运行，改改参数看看结果变化
3. **做练习**：每个文件底部有练习题，尝试自己写，或者让 AI 帮你写然后你来读懂
4. **配合 AI**：遇到不懂的地方，直接把代码贴给 Claude/ChatGPT 问

```bash
# 运行任意文件
python 01_basics/01_variables_and_types.py

# 安装依赖（第四阶段需要）
pip install requests fastapi uvicorn python-dotenv httpx
```

---

## 核心理念

> 你不需要记住所有语法，你需要**看懂代码在干什么**，并能**告诉 AI 你要什么**。

Vibecoding 的技能金字塔：
```
        /读懂复杂项目\
       /  调试和修改  \
      /   理解 AI 代码  \
     /    知道正确术语    \
    /    基础语法阅读能力   \
```

**你在这个仓库学到的，足够支撑 80% 的 vibecoding 场景。**
