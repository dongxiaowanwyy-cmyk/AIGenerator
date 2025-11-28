"""
配置管理模块
统一管理所有配置项，支持环境变量和secrets配置
"""
import os
from dataclasses import dataclass, field
from typing import Optional
from functools import lru_cache

try:
    import streamlit as st
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False


@dataclass
class LLMConfig:
    """LLM配置"""
    api_key: str = ""  # 从环境变量或secrets.toml加载
    api_base_url: str = "https://api.deepseek.com/v1/chat/completions"
    model_name: str = "deepseek-chat"
    temperature: float = 0.7
    max_tokens: int = 16000  # 增加token限制以支持生成更多测试用例
    timeout: int = 180  # 增加超时时间，支持长文本生成


@dataclass
class RAGConfig:
    """RAG检索配置"""
    top_k_cases: int = 3  # 检索历史用例数量
    top_k_knowledge: int = 3  # 检索知识片段数量
    min_similarity: float = 0.1  # 最小相似度阈值


@dataclass
class StorageConfig:
    """存储配置"""
    test_cases_path: str = "data/test_cases.csv"
    knowledge_segments_path: str = "data/knowledge_segments.csv"
    temp_dir: str = "temp"


@dataclass
class UIConfig:
    """UI配置"""
    page_title: str = "🤖 AI测试小秘书"
    page_layout: str = "wide"
    default_max_cases: int = 10


@dataclass
class Settings:
    """全局配置类"""
    llm: LLMConfig = field(default_factory=LLMConfig)
    rag: RAGConfig = field(default_factory=RAGConfig)
    storage: StorageConfig = field(default_factory=StorageConfig)
    ui: UIConfig = field(default_factory=UIConfig)
    
    def __post_init__(self):
        """初始化后加载环境变量和secrets"""
        self._load_api_key()
        self._ensure_directories()
    
    def _load_api_key(self):
        """从多个来源加载API密钥"""
        # 优先级: streamlit secrets > 环境变量 > 默认值
        api_key = None
        
        # 尝试从streamlit secrets获取
        if HAS_STREAMLIT:
            try:
                api_key = st.secrets.get("DEEPSEEK_API_KEY")
            except Exception:
                pass
        
        # 尝试从环境变量获取
        if not api_key:
            api_key = os.getenv("DEEPSEEK_API_KEY")
        
        if api_key:
            self.llm.api_key = api_key
    
    def _ensure_directories(self):
        """确保必要的目录存在"""
        os.makedirs(os.path.dirname(self.storage.test_cases_path) or ".", exist_ok=True)
        os.makedirs(os.path.dirname(self.storage.knowledge_segments_path) or ".", exist_ok=True)
        os.makedirs(self.storage.temp_dir, exist_ok=True)
    
    def is_api_key_valid(self) -> bool:
        """检查API密钥是否有效"""
        if not self.llm.api_key:
            return False
        if self.llm.api_key.startswith("sk-xxxx") or self.llm.api_key == "sk-your-actual-key-here":
            return False
        return True


@lru_cache()
def get_settings() -> Settings:
    """获取全局配置单例"""
    return Settings()

