# 本地知识库问答系统 (Local RAG System)

这是一个基于 LangChain 和 Ollama 构建的本地知识库问答系统。它可以通过一个简单的 Web 界面，让你与自己上传的 PDF 文档进行对话。

## 功能

- 从 `docs/` 目录加载 PDF 文件作为知识库。
- 使用大语言模型（通过 Ollama）理解和回答问题。
- 所有计算和数据都保留在本地，保证隐私安全。
- 提供一个基于 Streamlit 的简单易用的网页界面。

## 界面预览

![应用截图](img/app_screenshot.png)

## 技术栈

- **Python**: 主要编程语言
- **Streamlit**: 用于构建 Web 界面
- **LangChain**: 用于构建 RAG (Retrieval-Augmented Generation) 应用的核心框架
- **Ollama**: 在本地运行大语言模型（如 Qwen2, Llama3 等）
- **ChromaDB**: 用于存储文本向量的本地向量数据库

---

## 部署指南

请按照以下步骤在你的本地机器上部署和运行此项目。

### 1. 准备环境

**安装 Ollama**

本项目依赖 Ollama 来运行本地大语言模型。请先确保你已经安装并启动了 Ollama。

- **下载**: 前往 [Ollama 官网](https://ollama.com/) 下载并安装。
- **启动**: 在 Windows 上，通常从“开始”菜单启动 Ollama 即可。启动后，它的图标会出现在系统托盘中。

**下载所需的 Ollama 模型**

本项目需要两个模型：一个用于文本嵌入（`nomic-embed-text`），一个用于生成回答（`qwen2:7b`）。请打开终端并运行以下命令来下载它们：

```bash
ollama pull nomic-embed-text
ollama pull qwen2:7b
```

### 2. 设置项目

**克隆或下载项目**

将本项目代码下载到你的本地机器上。

**创建并激活 Python 虚拟环境**

在项目根目录下，打开终端并执行以下命令来创建和激活虚拟环境。我们推荐使用项目自带的 `rag-env` 环境。

```bash
# 如果 rag-env 不存在，可以创建一个新的
# python -m venv rag-env

# 激活虚拟环境 (Windows PowerShell)
.\rag-env\Scripts\Activate.ps1
```

### 3. 安装依赖

激活虚拟环境后，使用 `pip` 和 `requirements.txt` 文件来安装所有必需的 Python 库。

```bash
pip install -r requirements.txt
```

### 4. 准备你的文档

将你想要查询的 PDF 文件放入项目根目录下的 `docs` 文件夹中。如果该文件夹不存在，请手动创建一个。

### 5. 启动应用

所有准备工作就绪后，在终端（确保虚拟环境已激活）中运行以下命令来启动 Streamlit 应用：

```bash
streamlit run web_app.py
```

应用启动后，你的浏览器会自动打开一个新的页面，地址通常是 `http://localhost:8501`。

现在，你可以在网页上向你的文档提问了！

---

## 如何退出

- 在网页上，你可以点击 “退出” 按钮来停止应用。
- 在运行 `streamlit` 命令的终端里，按下 `Ctrl + C` 也可以停止服务。
