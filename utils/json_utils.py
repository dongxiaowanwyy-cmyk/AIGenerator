"""
JSON处理工具模块
提供安全的JSON解析和修复功能
"""
import json
from typing import Any, Optional, List
from json_repair import repair_json


def repair_and_parse(json_str: str) -> Optional[Any]:
    """
    修复并解析JSON字符串
    
    Args:
        json_str: JSON字符串
        
    Returns:
        解析后的对象，失败返回None
    """
    try:
        repaired = repair_json(json_str)
        return json.loads(repaired)
    except Exception:
        return None


def safe_parse_json(json_str: str, default: Any = None) -> Any:
    """
    安全解析JSON字符串
    
    Args:
        json_str: JSON字符串
        default: 解析失败时的默认值
        
    Returns:
        解析后的对象或默认值
    """
    if not json_str:
        return default
    
    result = repair_and_parse(json_str)
    return result if result is not None else default


def validate_test_cases(cases: Any) -> List[dict]:
    """
    验证测试用例格式
    
    Args:
        cases: 待验证的对象
        
    Returns:
        List[dict]: 验证后的测试用例列表
    """
    if not isinstance(cases, list):
        return []
    
    required_fields = ["用例编号", "步骤", "预期", "优先级"]
    validated = []
    
    for case in cases:
        if isinstance(case, dict):
            # 检查必需字段
            if all(field in case for field in required_fields):
                validated.append(case)
    
    return validated

