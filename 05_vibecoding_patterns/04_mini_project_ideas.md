# Vibecoding 实战项目创意

用 AI 来做这些项目，每个都有明确的学习目标。

---

## 入门级（完成前 3 个章节后可以做）

### 1. 命令行 Todo App
**学习目标**：文件读写、JSON、类、命令行参数
```
功能：添加/完成/删除/列出 todo，保存到 JSON 文件
提示词示例：帮我写一个 Python 命令行 todo app，
            用 JSON 文件保存数据，支持 add/done/list/delete 命令
```

### 2. 日记本
**学习目标**：文件操作、日期时间、字符串处理
```
功能：每天写日记，按日期查询，搜索关键词
```

### 3. 密码生成器
**学习目标**：random、string、命令行参数
```
功能：生成指定长度和复杂度的随机密码
```

---

## 进阶级（完成第 4 章后可以做）

### 4. 个人知识库助手
**学习目标**：文件读写、AI API、字符串处理
```
功能：把 markdown 笔记文件夹作为知识库，
      用 AI 回答关于这些笔记的问题
技术：anthropic SDK + 文件读取
```

### 5. 网页内容摘要工具
**学习目标**：HTTP 请求、HTML 解析、AI API
```
功能：输入 URL，自动抓取内容，让 AI 生成摘要
技术：requests + BeautifulSoup + Claude API
安装：pip install requests beautifulsoup4 anthropic
```

### 6. 批量图片描述生成器
**学习目标**：文件操作、AI 多模态 API、批量处理
```
功能：扫描文件夹里的图片，让 AI 生成每张图的描述
技术：Claude Vision API + pathlib
```

### 7. Slack/Discord Bot
**学习目标**：WebSocket、事件处理、AI API
```
功能：接收消息，调用 AI，回复答案
技术：discord.py 或 slack-bolt + anthropic
```

---

## 实用工具级

### 8. 简单的 AI 聊天 Web 应用
**学习目标**：FastAPI、HTML、JavaScript 基础
```
功能：网页版聊天界面，实时流式输出
技术：FastAPI + Server-Sent Events + Claude API
提示词：帮我创建一个 FastAPI + Claude API 的流式聊天 Web 应用，
        前端用纯 HTML+JS，不用框架
```

### 9. 代码解释器
**学习目标**：AI API、代码执行（subprocess）
```
功能：粘贴代码，AI 解释每一行，并可以运行代码
技术：Claude API + subprocess（安全执行代码）
```

### 10. 会议纪要生成器
**学习目标**：文件处理、AI API、结构化输出
```
功能：上传会议录音/文字稿，AI 生成结构化会议纪要
技术：anthropic + 文件上传
```

---

## 如何用 AI 开发这些项目

**推荐流程：**

1. **描述项目**（给 AI）
   > 帮我创建项目 [名字]。技术栈：Python, [具体库]。
   > 功能：[列出核心功能]。
   > 请生成完整的项目结构，包括 main.py、requirements.txt、.env.example、README.md

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **配置环境变量**
   ```bash
   cp .env.example .env
   # 编辑 .env 填入真实 API Key
   ```

4. **运行并测试**
   ```bash
   python main.py
   ```

5. **迭代改进**
   > 现在 [功能 X] 工作了，但是 [问题]，请修复...
   > 添加 [新功能]...
   > 我想改变 [某个行为] 为 [新行为]...

---

## 建议的学习顺序

```
Week 1-2:  做项目 1、2、3（巩固基础）
Week 3-4:  做项目 4 或 5（第一次调用 AI API）
Week 5-6:  做项目 8（第一个 Web 应用）
Week 7+:   根据兴趣选择，开始做你真正想要的东西
```

> 💡 **核心原则**：先让程序跑起来，再优化代码质量。
> 一个能运行的丑代码 > 一个完美的空项目。
