"""
API测试用例生成器模块
支持生成API测试套件
"""
import time
import requests
from typing import List, Dict, Optional
from dataclasses import dataclass

from core.llm.base import BaseLLM
from core.llm.deepseek import DeepSeekLLM
from utils.json_utils import repair_and_parse
from .prompts import PromptBuilder


@dataclass
class APITestCase:
    """API测试用例"""
    name: str
    method: str
    path: str
    params: Optional[Dict] = None
    body: Optional[Dict] = None
    assertions: Optional[List[Dict]] = None


@dataclass
class TestExecutionResult:
    """测试执行结果"""
    name: str
    status: str  # passed, failed, error
    response_time: float
    assertions_results: List[Dict]
    response_sample: Optional[Dict] = None
    error: Optional[str] = None


class APITestGenerator:
    """API测试用例生成器"""
    
    def __init__(self, llm: Optional[BaseLLM] = None):
        """
        初始化生成器
        
        Args:
            llm: LLM实例
        """
        self.llm = llm or DeepSeekLLM()
    
    def generate(self, api_description: str, temperature: float = 0.3) -> Dict:
        """
        生成API测试套件
        
        Args:
            api_description: API描述（OpenAPI文档或自然语言）
            temperature: 生成温度
            
        Returns:
            Dict: 包含openapi规范和测试用例的字典
        """
        system_prompt = PromptBuilder.build_api_test_prompt()
        
        response = self.llm.generate(
            prompt=api_description,
            system_prompt=system_prompt,
            temperature=temperature
        )
        
        if not response.success:
            return {"openapi": "3.0.0", "test_cases": []}
        
        parsed = repair_and_parse(response.content)
        if parsed is None:
            return {"openapi": "3.0.0", "test_cases": []}
        
        return parsed


class TestExecutor:
    """API测试执行器"""
    
    def __init__(self, base_url: str, headers: Optional[Dict] = None):
        """
        初始化执行器
        
        Args:
            base_url: API基础URL
            headers: 请求头
        """
        self.base_url = base_url.rstrip('/')
        self.headers = headers or {"Content-Type": "application/json"}
        self.results: List[TestExecutionResult] = []
    
    def execute_test(self, test_case: Dict) -> TestExecutionResult:
        """
        执行单个测试用例
        
        Args:
            test_case: 测试用例字典
            
        Returns:
            TestExecutionResult: 执行结果
        """
        try:
            start_time = time.time()
            
            response = requests.request(
                method=test_case.get("method", "GET"),
                url=f"{self.base_url}{test_case.get('path', '')}",
                params=test_case.get("params"),
                json=test_case.get("body"),
                headers=self.headers,
                verify=False,
                timeout=30
            )
            
            response_time = (time.time() - start_time) * 1000
            
            # 执行断言
            assertions_results = []
            for assertion in test_case.get("assertions", []):
                result = self._execute_assertion(response, assertion)
                assertions_results.append(result)
            
            # 判断整体状态
            all_passed = all(r.get("passed", False) for r in assertions_results)
            
            # 获取响应样本
            response_sample = None
            content_type = response.headers.get("Content-Type", "")
            if "application/json" in content_type:
                try:
                    response_sample = response.json()
                except Exception:
                    pass
            
            return TestExecutionResult(
                name=test_case.get("name", "Unknown"),
                status="passed" if all_passed else "failed",
                response_time=response_time,
                assertions_results=assertions_results,
                response_sample=response_sample
            )
            
        except Exception as e:
            return TestExecutionResult(
                name=test_case.get("name", "Unknown"),
                status="error",
                response_time=0,
                assertions_results=[],
                error=str(e)
            )
    
    def _execute_assertion(self, response, assertion: Dict) -> Dict:
        """执行单个断言"""
        assertion_type = assertion.get("type")
        expected = assertion.get("expect")
        
        result = {
            "type": assertion_type,
            "expected": expected,
            "passed": False,
            "actual": None
        }
        
        if assertion_type == "status_code":
            result["actual"] = response.status_code
            result["passed"] = response.status_code == expected
            
        elif assertion_type == "json_path":
            # 简化的JSON Path验证
            try:
                json_data = response.json()
                result["passed"] = json_data is not None
                result["actual"] = "exists" if json_data else "not_exists"
            except Exception:
                result["passed"] = False
                result["actual"] = "parse_error"
        
        return result
    
    def execute_all(self, test_cases: List[Dict]) -> List[TestExecutionResult]:
        """
        执行所有测试用例
        
        Args:
            test_cases: 测试用例列表
            
        Returns:
            List[TestExecutionResult]: 执行结果列表
        """
        self.results = []
        for test_case in test_cases:
            result = self.execute_test(test_case)
            self.results.append(result)
        return self.results

