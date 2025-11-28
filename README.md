# 🤖 AI测试用例生成器（知识库增强版）

基于LLM+RAG技术的智能测试用例生成工具，通过检索增强生成技术，结合领域知识和历史用例，生成高质量的测试用例。

![AI测试用例生成器](https://img.shields.io/badge/AI-测试用例生成器-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)

## ✨ 功能特点

- 📝 从自然语言需求描述生成测试用例
- 📚 上传PDF文档构建领域特定知识库
- 🔍 自动检索并利用相关知识来提升测试用例质量
- 💾 从历史测试用例中学习，改进未来生成效果
- 🧠 支持基于知识增强和基础测试用例生成
- 📊 基于Streamlit的简单直观用户界面

## 📁 项目结构

```
AITester/
├── config/                 # 配置模块
│   ├── __init__.py
│   └── settings.py         # 配置管理
├── core/                   # 核心功能模块
│   ├── llm/                # LLM调用模块
│   │   ├── base.py         # LLM基类
│   │   └── deepseek.py     # DeepSeek实现
│   ├── rag/                # RAG检索模块
│   │   ├── retriever.py    # 检索器
│   │   └── vectorizer.py   # 向量化工具
│   └── document/           # 文档处理模块
│       ├── parser.py       # 文档解析器
│       └── loader.py       # 文档加载器
├── data/                   # 数据层模块
│   ├── case_repository.py  # 测试用例仓库
│   └── knowledge_base.py   # 知识库管理
├── generators/             # 生成器模块
│   ├── prompts.py          # 提示词模板
│   └── test_case_generator.py  # 测试用例生成器
├── ui/                     # UI模块
│   ├── components/         # UI组件
│   │   ├── sidebar.py      # 侧边栏
│   │   └── display.py      # 展示组件
│   ├── pages/              # 页面
│   │   ├── test_case_page.py   # 测试用例生成页
│   │   └── knowledge_page.py   # 知识库管理页
│   ├── styles.py           # 样式定义
│   └── app.py              # 应用主模块
├── utils/                  # 工具模块
│   ├── json_utils.py       # JSON处理工具
│   └── file_utils.py       # 文件操作工具
├── main.py                 # 主入口
├── requirements.txt        # 依赖清单
└── README.md               # 说明文档
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API密钥

方式一：使用Streamlit secrets（推荐）

创建 `.streamlit/secrets.toml` 文件：
```toml
DEEPSEEK_API_KEY = "your-api-key-here"
```

方式二：使用环境变量
```bash
export DEEPSEEK_API_KEY="your-api-key-here"
```

### 3. 启动应用

```bash
streamlit run main.py
```

## 📖 使用指南

### 生成测试用例

1. 进入"生成测试用例"选项卡
2. 在文本框中输入需求描述
3. 选择是否启用知识库增强
4. 点击"生成测试用例"按钮
5. 查看并导出生成的测试用例

### 管理知识库

1. 进入"知识库管理"选项卡
2. 上传PDF格式的领域文档
3. 点击"处理文档"按钮
4. 系统会自动分段并建立索引

## 🔧 架构说明

### RAG增强流程

```
用户需求 → TF-IDF向量化 → 检索相似知识 → 构建增强提示 → LLM生成 → 测试用例
     ↓                         ↓
历史用例库 ←──────────────── 知识库
```

### 模块职责

| 模块 | 职责 |
|------|------|
| `config` | 统一管理配置项，支持多来源配置 |
| `core/llm` | 封装LLM调用，支持扩展不同服务商 |
| `core/rag` | 实现RAG检索逻辑 |
| `core/document` | 处理各类文档的解析和分段 |
| `data` | 管理数据持久化 |
| `generators` | 核心业务逻辑，整合各模块生成用例 |
| `ui` | Streamlit界面实现 |
| `utils` | 通用工具函数 |

## 🛠️ 扩展开发

### 添加新的LLM服务

1. 在 `core/llm/` 下创建新的实现类
2. 继承 `BaseLLM` 基类
3. 实现 `generate()` 和 `is_available()` 方法

```python
from core.llm.base import BaseLLM, LLMResponse

class CustomLLM(BaseLLM):
    def generate(self, prompt, system_prompt="", temperature=0.7, max_tokens=4000):
        # 实现调用逻辑
        pass
    
    def is_available(self):
        # 检查服务可用性
        pass
```

### 添加新的文档格式支持

1. 在 `core/document/parser.py` 中创建新的解析器类
2. 继承 `BaseParser` 基类
3. 在 `DocumentLoader` 中注册解析器

## 📝 示例

输入需求：
```
需要实现一个登录系统，具有用户名/密码认证、密码恢复、
连续3次失败后账户锁定、以及记住我功能。
```

输出测试用例：
```json
[
  {
    "用例编号": "TC-LOGIN-01",
    "步骤": "输入正确的用户名和密码，点击登录",
    "预期": "登录成功，跳转到首页",
    "优先级": 1
  },
  {
    "用例编号": "TC-LOGIN-02",
    "步骤": "输入错误密码3次",
    "预期": "账户被锁定，显示锁定提示",
    "优先级": 1
  }
]
```

## 📄 许可证

[MIT License](LICENSE)

---

Made with ❤️ by AI Tester Team
