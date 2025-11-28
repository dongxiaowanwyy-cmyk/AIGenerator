"""
测试用例仓库模块
管理历史测试用例的存储和检索
"""
import os
import json
from typing import List, Optional
import pandas as pd
from json_repair import repair_json

from config.settings import get_settings


class CaseRepository:
    """测试用例仓库"""
    
    def __init__(self, csv_path: Optional[str] = None):
        """
        初始化仓库
        
        Args:
            csv_path: CSV文件路径，默认使用配置值
        """
        settings = get_settings()
        self.csv_path = csv_path or settings.storage.test_cases_path
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """确保CSV文件存在"""
        if not os.path.exists(self.csv_path):
            os.makedirs(os.path.dirname(self.csv_path) or ".", exist_ok=True)
            with open(self.csv_path, 'w', encoding='utf-8') as f:
                f.write("需求描述,测试用例\n")
    
    def _parse_json(self, json_str) -> List:
        """安全解析JSON字符串"""
        if pd.isna(json_str):
            return []
        try:
            cleaned_str = str(json_str).replace("'", "\"").strip()
            return json.loads(repair_json(cleaned_str))
        except Exception:
            return []
    
    def load(self) -> pd.DataFrame:
        """
        加载所有测试用例
        
        Returns:
            pd.DataFrame: 测试用例DataFrame
        """
        try:
            df = pd.read_csv(self.csv_path)
            
            if '需求描述' not in df.columns or '测试用例' not in df.columns:
                return pd.DataFrame(columns=['需求描述', '测试用例'])
            
            df['测试用例'] = df['测试用例'].apply(self._parse_json)
            return df
            
        except Exception:
            return pd.DataFrame(columns=['需求描述', '测试用例'])
    
    def save(self, requirement: str, test_cases: List[dict]):
        """
        保存新的测试用例
        
        Args:
            requirement: 需求描述
            test_cases: 测试用例列表
        """
        df = self.load()
        new_row = pd.DataFrame({
            '需求描述': [requirement],
            '测试用例': [json.dumps(test_cases, ensure_ascii=False)]
        })
        df = pd.concat([df, new_row], ignore_index=True)
        
        # 保存时将测试用例转回字符串
        df_to_save = df.copy()
        df_to_save['测试用例'] = df_to_save['测试用例'].apply(
            lambda x: json.dumps(x, ensure_ascii=False) if isinstance(x, list) else x
        )
        df_to_save.to_csv(self.csv_path, index=False)
    
    def count(self) -> int:
        """获取用例数量"""
        try:
            df = pd.read_csv(self.csv_path)
            return len(df)
        except Exception:
            return 0
    
    def clear(self):
        """清空所有用例"""
        with open(self.csv_path, 'w', encoding='utf-8') as f:
            f.write("需求描述,测试用例\n")

