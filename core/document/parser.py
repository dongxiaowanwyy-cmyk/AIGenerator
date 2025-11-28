"""
文档解析器模块
支持PDF等多种格式的文档解析和分段
"""
import os
import re
import uuid
from datetime import datetime
from typing import List, Optional
from dataclasses import dataclass
from abc import ABC, abstractmethod

import PyPDF2

from config.settings import get_settings


@dataclass
class DocumentSegment:
    """文档片段"""
    segment_id: str
    document_name: str
    page_num: int
    content: str
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            'segment_id': self.segment_id,
            'document_name': self.document_name,
            'page_num': self.page_num,
            'content': self.content
        }


class BaseParser(ABC):
    """文档解析器基类"""
    
    @abstractmethod
    def parse(self, file_path: str, original_name: str) -> List[DocumentSegment]:
        """
        解析文档并返回片段列表
        
        Args:
            file_path: 文件路径
            original_name: 原始文件名
            
        Returns:
            List[DocumentSegment]: 文档片段列表
        """
        pass
    
    @abstractmethod
    def get_supported_extensions(self) -> List[str]:
        """获取支持的文件扩展名"""
        pass


class PDFParser(BaseParser):
    """PDF文档解析器"""
    
    def __init__(self, min_paragraph_length: int = 20):
        """
        初始化PDF解析器
        
        Args:
            min_paragraph_length: 最小段落长度，过短的段落将被过滤
        """
        self.min_paragraph_length = min_paragraph_length
        self.settings = get_settings()
    
    def get_supported_extensions(self) -> List[str]:
        return ['.pdf']
    
    def parse(self, file_path: str, original_name: str) -> List[DocumentSegment]:
        """
        解析PDF文档
        
        Args:
            file_path: PDF文件路径
            original_name: 原始文件名
            
        Returns:
            List[DocumentSegment]: 文档片段列表
        """
        segments = []
        filename = os.path.basename(file_path)
        
        try:
            pdf_reader = PyPDF2.PdfReader(file_path)
            total_pages = len(pdf_reader.pages)
            
            for page_num in range(total_pages):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                
                if not text:
                    continue
                
                # 按段落分割
                paragraphs = re.split(r'\n\s*\n', text)
                
                for i, paragraph in enumerate(paragraphs):
                    paragraph = paragraph.strip()
                    # 过滤过短的段落
                    if len(paragraph) >= self.min_paragraph_length:
                        segment = DocumentSegment(
                            segment_id=f"{filename}_{page_num}_{i}",
                            document_name=original_name,
                            page_num=page_num + 1,
                            content=paragraph
                        )
                        segments.append(segment)
            
            return segments
            
        except Exception as e:
            raise ValueError(f"PDF解析失败: {str(e)}")
    
    def save_uploaded_file(self, uploaded_file) -> str:
        """
        保存上传的文件到临时目录
        
        Args:
            uploaded_file: Streamlit上传的文件对象
            
        Returns:
            str: 保存后的文件路径
        """
        # 生成唯一文件名
        filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:8]}.pdf"
        filepath = os.path.join(self.settings.storage.temp_dir, filename)
        
        os.makedirs(self.settings.storage.temp_dir, exist_ok=True)
        
        with open(filepath, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        return filepath
    
    def parse_uploaded_file(self, uploaded_file) -> tuple:
        """
        解析上传的PDF文件
        
        Args:
            uploaded_file: Streamlit上传的文件对象
            
        Returns:
            tuple: (segments, segment_count, page_count)
        """
        filepath = self.save_uploaded_file(uploaded_file)
        
        try:
            segments = self.parse(filepath, uploaded_file.name)
            
            # 获取页数
            with open(filepath, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                page_count = len(pdf_reader.pages)
            
            return segments, len(segments), page_count
            
        except Exception as e:
            # 清理临时文件
            if os.path.exists(filepath):
                os.remove(filepath)
            raise e

