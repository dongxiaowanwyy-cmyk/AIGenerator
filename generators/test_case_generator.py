"""
测试用例生成器模块
核心业务逻辑，整合LLM和RAG生成测试用例
"""
from typing import List, Dict, Optional
from dataclasses import dataclass

from core.llm.base import BaseLLM
from core.llm.deepseek import DeepSeekLLM
from core.rag.retriever import CaseRetriever, KnowledgeRetriever
from data.case_repository import CaseRepository
from data.knowledge_base import KnowledgeBase
from utils.json_utils import repair_and_parse, validate_test_cases
from .prompts import PromptBuilder


@dataclass
class GenerationResult:
    """生成结果"""
    test_cases: List[Dict]
    success: bool
    error_message: Optional[str] = None
    similar_cases: Optional[List] = None
    knowledge_segments: Optional[List[Dict]] = None


class TestCaseGenerator:
    """测试用例生成器"""
    
    def __init__(
        self,
        llm: Optional[BaseLLM] = None,
        case_repository: Optional[CaseRepository] = None,
        knowledge_base: Optional[KnowledgeBase] = None
    ):
        """
        初始化生成器
        
        Args:
            llm: LLM实例，默认使用DeepSeek
            case_repository: 用例仓库实例
            knowledge_base: 知识库实例
        """
        self.llm = llm or DeepSeekLLM()
        self.case_repository = case_repository or CaseRepository()
        self.knowledge_base = knowledge_base or KnowledgeBase()
    
    def generate(
        self,
        requirement: str,
        max_cases: int = 10,
        temperature: float = 0.7,
        use_enhancement: bool = True
    ) -> GenerationResult:
        """
        生成测试用例
        
        Args:
            requirement: 需求描述
            max_cases: 最大用例数
            temperature: 生成温度
            use_enhancement: 是否使用RAG增强
            
        Returns:
            GenerationResult: 生成结果
        """
        similar_cases = None
        knowledge_segments = None
        
        # 构建提示词
        if use_enhancement:
            # 检索相关内容
            similar_cases = self._retrieve_similar_cases(requirement)
            knowledge_segments = self._retrieve_knowledge(requirement)
            
            system_prompt = PromptBuilder.build_enhanced_prompt(
                max_cases=max_cases,
                history_cases=similar_cases,
                knowledge_segments=knowledge_segments
            )
        else:
            system_prompt = PromptBuilder.build_basic_prompt(max_cases)
        
        # 调用LLM生成
        response = self.llm.generate(
            prompt=requirement,
            system_prompt=system_prompt,
            temperature=temperature
        )
        
        if not response.success:
            return GenerationResult(
                test_cases=[],
                success=False,
                error_message=response.error_message
            )
        
        # 解析响应
        parsed = repair_and_parse(response.content)
        if parsed is None:
            return GenerationResult(
                test_cases=[],
                success=False,
                error_message="JSON解析失败"
            )
        
        # 验证用例格式
        test_cases = validate_test_cases(parsed)
        
        return GenerationResult(
            test_cases=test_cases,
            success=True,
            similar_cases=similar_cases,
            knowledge_segments=knowledge_segments
        )
    
    def _retrieve_similar_cases(self, query: str) -> List:
        """检索相似的历史用例"""
        try:
            cases_df = self.case_repository.load()
            if cases_df.empty:
                return []
            
            retriever = CaseRetriever(cases_df)
            return retriever.get_cases_for_prompt(query)
        except Exception:
            return []
    
    def _retrieve_knowledge(self, query: str) -> List[Dict]:
        """检索相关知识"""
        try:
            knowledge_df = self.knowledge_base.load()
            if knowledge_df.empty:
                return []
            
            retriever = KnowledgeRetriever(knowledge_df)
            return retriever.get_knowledge_for_prompt(query)
        except Exception:
            return []
    
    def test_connection(self) -> bool:
        """测试LLM连接"""
        result = self.generate(
            requirement="测试连接：用户登录功能",
            max_cases=1,
            use_enhancement=False
        )
        return result.success and len(result.test_cases) > 0

