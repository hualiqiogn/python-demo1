# 🚀 Python Demo1 - 工程化大模型对话 Starter Kit

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/OpenAI-Compatible-green?logo=openai" alt="OpenAI Compatible">
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License">
</p>

专为零基础开发者设计的 Python 大模型 API 调用入门项目。摒弃网上泛滥的“玩具代码”，用最纯粹、规范的 Python 代码，带你跑通**多轮对话记忆**与**流式打字机输出**，掌握企业级 AI 应用开发的第一步。

## ✨ 核心特性

- 🛡️ **安全第一**：强制使用 `.env` + `.gitignore` 管理密钥，从根源杜绝 API Key 泄露风险。
- 🧠 **多轮记忆**：原生维护对话上下文历史，AI 能记住你们之前聊过的所有内容。
- ⚡ **流式输出**：基于生成器实现实时逐字输出，告别漫长的白屏等待。
- 📦 **结构清晰**：配置、核心逻辑、交互入口严格分离，符合现代软件工程规范。
- ✅ **Fail-Fast 校验**：启动时自动校验环境变量，报错信息精准定位问题。

## 🛠️ 快速开始

### 1. 克隆项目
```bash
git clone https://github.com/hualiqiogn/python-demo1.git
cd python-demo1
2. 安装依赖
建议使用虚拟环境隔离依赖：

python -m venv venv
# Windows 激活虚拟环境
venv\Scripts\activate
# Mac/Linux 激活虚拟环境
# source venv/bin/activate

pip install -r requirements.txt
3. 配置密钥（关键步骤）
本项目不包含真实密钥文件，你需要手动创建：

复制环境变量示例文件：
cp .env.example .env
用文本编辑器打开 .env 文件，将占位符替换为你的真实 API Key（支持阿里云百炼、Moonshot、智谱等所有兼容 OpenAI 协议的平台）：
LLM_API_KEY=sk-你的真实API密钥
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL=qwen-max
⚠️ Windows 用户注意：请确保文件名严格为 .env，而非 .env.txt。可在文件夹选项中开启「显示文件扩展名」进行确认。

4. 运行对话
python main.py
运行后可输入 exit 退出程序，输入 clear 清空当前对话记忆。

📂 项目结构
python-demo1/
├── .env.example         # 环境变量模板（提交到 Git，作为配置说明书）
├── .env                 # 真实密钥文件（仅本地存在，绝不提交！）
├── .gitignore           # Git 忽略规则（安全防线）
├── config.py            # 配置管理（安全读取环境变量 + 启动校验）
├── chat_bot.py          # 核心逻辑（多轮对话 + 流式输出生成器封装）
├── main.py              # CLI 交互入口
└── requirements.txt     # Python 依赖清单
💡 进阶学习路线
当你跑通了这个基础项目，建议按以下顺序继续升级：

Function Calling：修改 chat_bot.py，让 AI 能够调用你编写的 Python 函数（如查询天气、执行数据库查询）。
RAG 检索增强生成：引入向量数据库，让 AI 基于你上传的私有文档回答问题，解决大模型幻觉问题。
Agent 智能体：学习 LangChain / LlamaIndex 框架，让 AI 具备自主规划、拆解任务并执行的能力。