"""
文档加载器模块
统一管理文档的加载和处理
"""
from typing import List, Optional, Type
from .parser import BaseParser, PDFParser, DocumentSegment


class DocumentLoader:
    """文档加载器"""
    
    def __init__(self):
        self._parsers: dict = {}
        self._register_default_parsers()
    
    def _register_default_parsers(self):
        """注册默认解析器"""
        self.register_parser(PDFParser())
    
    def register_parser(self, parser: BaseParser):
        """
        注册文档解析器
        
        Args:
            parser: 解析器实例
        """
        for ext in parser.get_supported_extensions():
            self._parsers[ext.lower()] = parser
    
    def get_parser(self, file_extension: str) -> Optional[BaseParser]:
        """
        获取对应扩展名的解析器
        
        Args:
            file_extension: 文件扩展名
            
        Returns:
            Optional[BaseParser]: 解析器实例或None
        """
        return self._parsers.get(file_extension.lower())
    
    def is_supported(self, file_extension: str) -> bool:
        """
        检查文件扩展名是否支持
        
        Args:
            file_extension: 文件扩展名
            
        Returns:
            bool: 是否支持
        """
        return file_extension.lower() in self._parsers
    
    def get_supported_extensions(self) -> List[str]:
        """获取所有支持的文件扩展名"""
        return list(self._parsers.keys())
    
    def load(self, file_path: str, original_name: str) -> List[DocumentSegment]:
        """
        加载并解析文档
        
        Args:
            file_path: 文件路径
            original_name: 原始文件名
            
        Returns:
            List[DocumentSegment]: 文档片段列表
        """
        import os
        ext = os.path.splitext(file_path)[1].lower()
        
        parser = self.get_parser(ext)
        if not parser:
            raise ValueError(f"不支持的文件格式: {ext}")
        
        return parser.parse(file_path, original_name)

