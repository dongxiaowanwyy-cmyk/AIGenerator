"""
检索器模块
提供历史用例检索和知识库检索功能
"""
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import pandas as pd
from .vectorizer import TFIDFVectorizer
from config.settings import get_settings


@dataclass
class RetrievalResult:
    """检索结果"""
    content: Any
    score: float
    metadata: Optional[Dict] = None


class CaseRetriever:
    """历史测试用例检索器"""
    
    def __init__(self, cases_df: pd.DataFrame):
        """
        初始化检索器
        
        Args:
            cases_df: 包含'需求描述'和'测试用例'列的DataFrame
        """
        self.cases_df = cases_df
        self.vectorizer = TFIDFVectorizer()
        self.settings = get_settings()
        
        if not cases_df.empty and '需求描述' in cases_df.columns:
            self.vectorizer.fit(cases_df['需求描述'].tolist())
    
    def retrieve(
        self,
        query: str,
        top_k: Optional[int] = None
    ) -> List[RetrievalResult]:
        """
        检索相似的历史用例
        
        Args:
            query: 查询需求描述
            top_k: 返回数量，默认使用配置值
            
        Returns:
            List[RetrievalResult]: 检索结果列表
        """
        if self.cases_df.empty:
            return []
        
        top_k = top_k or self.settings.rag.top_k_cases
        similar_indices = self.vectorizer.find_similar(
            query,
            top_k=top_k,
            min_similarity=self.settings.rag.min_similarity
        )
        
        results = []
        for idx, score in similar_indices:
            row = self.cases_df.iloc[idx]
            results.append(RetrievalResult(
                content=row['测试用例'],
                score=score,
                metadata={'需求描述': row['需求描述']}
            ))
        
        return results
    
    def get_cases_for_prompt(self, query: str, top_k: Optional[int] = None) -> List[Any]:
        """
        获取用于提示词的历史用例
        
        Args:
            query: 查询需求描述
            top_k: 返回数量
            
        Returns:
            List: 测试用例列表
        """
        results = self.retrieve(query, top_k)
        return [r.content for r in results]


class KnowledgeRetriever:
    """知识库检索器"""
    
    def __init__(self, knowledge_df: pd.DataFrame):
        """
        初始化检索器
        
        Args:
            knowledge_df: 包含知识片段的DataFrame
        """
        self.knowledge_df = knowledge_df
        self.vectorizer = TFIDFVectorizer()
        self.settings = get_settings()
        
        if not knowledge_df.empty and 'content' in knowledge_df.columns:
            self.vectorizer.fit(knowledge_df['content'].tolist())
    
    def retrieve(
        self,
        query: str,
        top_k: Optional[int] = None
    ) -> List[RetrievalResult]:
        """
        检索相关知识片段
        
        Args:
            query: 查询文本
            top_k: 返回数量，默认使用配置值
            
        Returns:
            List[RetrievalResult]: 检索结果列表
        """
        if self.knowledge_df.empty:
            return []
        
        top_k = top_k or self.settings.rag.top_k_knowledge
        
        try:
            similar_indices = self.vectorizer.find_similar(
                query,
                top_k=top_k,
                min_similarity=self.settings.rag.min_similarity
            )
            
            results = []
            for idx, score in similar_indices:
                row = self.knowledge_df.iloc[idx]
                results.append(RetrievalResult(
                    content=row['content'],
                    score=score,
                    metadata={
                        'document': row['document_name'],
                        'page': row['page_num'],
                        'segment_id': row['segment_id']
                    }
                ))
            
            return results
        except Exception:
            return []
    
    def get_knowledge_for_prompt(self, query: str, top_k: Optional[int] = None) -> List[Dict]:
        """
        获取用于提示词的知识片段
        
        Args:
            query: 查询文本
            top_k: 返回数量
            
        Returns:
            List[Dict]: 知识片段列表
        """
        results = self.retrieve(query, top_k)
        return [
            {
                'document': r.metadata['document'],
                'page': r.metadata['page'],
                'content': r.content
            }
            for r in results
        ]

