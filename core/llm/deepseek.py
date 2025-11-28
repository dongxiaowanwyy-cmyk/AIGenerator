"""
DeepSeek LLM实现
支持DeepSeek API调用
"""
import requests
from typing import Optional
from .base import BaseLLM, LLMResponse
from config.settings import get_settings


class DeepSeekLLM(BaseLLM):
    """DeepSeek LLM实现"""
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        api_base_url: Optional[str] = None,
        model_name: Optional[str] = None
    ):
        settings = get_settings()
        self.api_key = api_key or settings.llm.api_key
        self.api_base_url = api_base_url or settings.llm.api_base_url
        self.model_name = model_name or settings.llm.model_name
        self.timeout = settings.llm.timeout
    
    def _get_headers(self) -> dict:
        """获取请求头"""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def generate(
        self,
        prompt: str,
        system_prompt: str = "",
        temperature: float = 0.7,
        max_tokens: int = 4000
    ) -> LLMResponse:
        """调用DeepSeek API生成响应"""
        
        if not self.is_available():
            return LLMResponse(
                content="",
                success=False,
                error_message="API密钥未配置或无效"
            )
        
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        payload = {
            "model": self.model_name,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        try:
            response = requests.post(
                self.api_base_url,
                headers=self._get_headers(),
                json=payload,
                timeout=self.timeout,
                verify=True
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data["choices"][0]["message"]["content"]
                return LLMResponse(
                    content=content,
                    success=True,
                    raw_response=data
                )
            else:
                error_msg = f"API请求失败: {response.status_code}"
                if response.text:
                    error_msg += f" - {response.text}"
                return LLMResponse(
                    content="",
                    success=False,
                    error_message=error_msg
                )
        
        except requests.exceptions.Timeout:
            return LLMResponse(
                content="",
                success=False,
                error_message="API请求超时，请稍后重试"
            )
        except requests.exceptions.ConnectionError:
            return LLMResponse(
                content="",
                success=False,
                error_message="网络连接错误，请检查网络连接"
            )
        except Exception as e:
            return LLMResponse(
                content="",
                success=False,
                error_message=f"AI服务调用失败：{str(e)}"
            )
    
    def is_available(self) -> bool:
        """检查服务是否可用"""
        if not self.api_key:
            return False
        if self.api_key.startswith("sk-xxxx") or self.api_key == "sk-your-actual-key-here":
            return False
        return True

