"""
LLM基类定义
提供统一的LLM调用接口，方便扩展不同的LLM服务
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class LLMResponse:
    """LLM响应封装"""
    content: str
    success: bool
    error_message: Optional[str] = None
    raw_response: Optional[dict] = None


class BaseLLM(ABC):
    """LLM基类"""
    
    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_prompt: str = "",
        temperature: float = 0.7,
        max_tokens: int = 4000
    ) -> LLMResponse:
        """
        生成文本响应
        
        Args:
            prompt: 用户输入提示
            system_prompt: 系统提示
            temperature: 生成温度
            max_tokens: 最大token数
            
        Returns:
            LLMResponse: 响应对象
        """
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """检查LLM服务是否可用"""
        pass

