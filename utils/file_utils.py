"""
文件操作工具模块
"""
import os
from typing import Optional


def ensure_directory(path: str) -> str:
    """
    确保目录存在
    
    Args:
        path: 目录路径或文件路径
        
    Returns:
        str: 目录路径
    """
    if os.path.isfile(path):
        directory = os.path.dirname(path)
    else:
        directory = path
    
    if directory:
        os.makedirs(directory, exist_ok=True)
    
    return directory


def get_file_extension(filename: str) -> str:
    """
    获取文件扩展名（小写）
    
    Args:
        filename: 文件名
        
    Returns:
        str: 扩展名（包含点号）
    """
    return os.path.splitext(filename)[1].lower()


def safe_delete_file(filepath: str) -> bool:
    """
    安全删除文件
    
    Args:
        filepath: 文件路径
        
    Returns:
        bool: 是否成功
    """
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
        return True
    except Exception:
        return False

