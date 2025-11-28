"""
向量化工具模块
提供文本向量化功能，支持TF-IDF和未来可能的embedding扩展
"""
from typing import List, Optional
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer as SklearnTfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TFIDFVectorizer:
    """TF-IDF向量化器"""
    
    def __init__(self):
        self._vectorizer: Optional[SklearnTfidfVectorizer] = None
        self._matrix = None
        self._documents: List[str] = []
    
    def fit(self, documents: List[str]) -> 'TFIDFVectorizer':
        """
        拟合文档集合
        
        Args:
            documents: 文档列表
            
        Returns:
            self
        """
        self._documents = documents
        self._vectorizer = SklearnTfidfVectorizer()
        self._matrix = self._vectorizer.fit_transform(documents)
        return self
    
    def find_similar(
        self,
        query: str,
        top_k: int = 3,
        min_similarity: float = 0.0
    ) -> List[tuple]:
        """
        查找与查询最相似的文档
        
        Args:
            query: 查询文本
            top_k: 返回top k个结果
            min_similarity: 最小相似度阈值
            
        Returns:
            List[tuple]: (索引, 相似度) 的列表
        """
        if not self._vectorizer or self._matrix is None:
            return []
        
        # 计算查询向量
        query_vec = self._vectorizer.transform([query])
        
        # 计算余弦相似度
        similarities = cosine_similarity(query_vec, self._matrix).flatten()
        
        # 获取top k索引
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        # 过滤低相似度结果
        results = [
            (int(idx), float(similarities[idx]))
            for idx in top_indices
            if similarities[idx] >= min_similarity
        ]
        
        return results
    
    @property
    def documents(self) -> List[str]:
        """获取已拟合的文档列表"""
        return self._documents

