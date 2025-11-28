"""
知识库模块
管理知识片段的存储和检索
"""
import os
from typing import List, Optional
import pandas as pd

from config.settings import get_settings
from core.document.parser import DocumentSegment


class KnowledgeBase:
    """知识库管理"""
    
    def __init__(self, csv_path: Optional[str] = None):
        """
        初始化知识库
        
        Args:
            csv_path: CSV文件路径，默认使用配置值
        """
        settings = get_settings()
        self.csv_path = csv_path or settings.storage.knowledge_segments_path
        self._columns = ['segment_id', 'document_name', 'page_num', 'content']
    
    def load(self) -> pd.DataFrame:
        """
        加载所有知识片段
        
        Returns:
            pd.DataFrame: 知识片段DataFrame
        """
        try:
            if os.path.exists(self.csv_path):
                return pd.read_csv(self.csv_path)
            else:
                return pd.DataFrame(columns=self._columns)
        except Exception:
            return pd.DataFrame(columns=self._columns)
    
    def save_segments(self, segments: List[DocumentSegment]) -> int:
        """
        保存文档片段
        
        Args:
            segments: 文档片段列表
            
        Returns:
            int: 保存后的总片段数
        """
        # 转换为DataFrame
        new_data = [seg.to_dict() for seg in segments]
        df_new = pd.DataFrame(new_data)
        
        # 合并现有数据
        if os.path.exists(self.csv_path):
            df_existing = pd.read_csv(self.csv_path)
            df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        else:
            os.makedirs(os.path.dirname(self.csv_path) or ".", exist_ok=True)
            df_combined = df_new
        
        df_combined.to_csv(self.csv_path, index=False)
        return len(df_combined)
    
    def count(self) -> int:
        """获取片段数量"""
        try:
            if os.path.exists(self.csv_path):
                df = pd.read_csv(self.csv_path)
                return len(df)
            return 0
        except Exception:
            return 0
    
    def get_documents(self) -> List[str]:
        """获取所有文档名称"""
        df = self.load()
        if df.empty:
            return []
        return df['document_name'].unique().tolist()
    
    def get_segments_by_document(self, document_name: str) -> pd.DataFrame:
        """
        获取指定文档的所有片段
        
        Args:
            document_name: 文档名称
            
        Returns:
            pd.DataFrame: 片段DataFrame
        """
        df = self.load()
        if df.empty:
            return df
        return df[df['document_name'] == document_name]
    
    def delete_document(self, document_name: str) -> bool:
        """
        删除指定文档的所有片段
        
        Args:
            document_name: 文档名称
            
        Returns:
            bool: 是否成功
        """
        try:
            df = self.load()
            if df.empty:
                return True
            
            df = df[df['document_name'] != document_name]
            df.to_csv(self.csv_path, index=False)
            return True
        except Exception:
            return False
    
    def clear(self):
        """清空知识库"""
        df = pd.DataFrame(columns=self._columns)
        os.makedirs(os.path.dirname(self.csv_path) or ".", exist_ok=True)
        df.to_csv(self.csv_path, index=False)

