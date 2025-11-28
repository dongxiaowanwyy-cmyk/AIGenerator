"""
提示词模板模块
管理各种场景的提示词模板
"""
from typing import List, Dict, Optional


class PromptBuilder:
    """提示词构建器"""
    
    @staticmethod
    def build_basic_prompt(max_cases: int = 10) -> str:
        """
        构建基础测试用例生成提示词
        
        Args:
            max_cases: 最大用例数
            
        Returns:
            str: 系统提示词
        """
        return f"""你是一名测试老司机，请为以下需求生成{max_cases}条测试用例：

要求：
1. 输出格式为JSON数组，每个对象包含字段：
   - 用例编号（格式TC-模块-序号，如TC-LOGIN-01）
   - 步骤（简明步骤描述）
   - 预期（预期结果）
   - 优先级（1-5，1为最高）
2. 包含正向和异常场景
3. 按优先级从高到低排序
4. 仅返回合法JSON，不要额外解释"""

    @staticmethod
    def build_enhanced_prompt(
        max_cases: int = 10,
        history_cases: Optional[List] = None,
        knowledge_segments: Optional[List[Dict]] = None
    ) -> str:
        """
        构建增强版测试用例生成提示词
        
        Args:
            max_cases: 最大用例数
            history_cases: 历史用例列表
            knowledge_segments: 知识片段列表
            
        Returns:
            str: 系统提示词
        """
        # 构建历史用例上下文
        context = ""
        if history_cases:
            context = "\n".join([
                f"历史用例{idx + 1}: {case}"
                for idx, case in enumerate(history_cases)
            ])
        
        # 构建知识库上下文
        knowledge_context = ""
        if knowledge_segments and len(knowledge_segments) > 0:
            knowledge_items = [
                f"文档《{item['document']}》第{item['page']}页：{item['content']}"
                for item in knowledge_segments
            ]
            knowledge_context = "参考知识：\n" + "\n\n".join(knowledge_items)
        
        return f"""你是一名测试老司机，请基于以下历史用例和知识库生成{max_cases}条新用例：
{context}

{knowledge_context}

要求：
1. 输出格式为JSON数组，每个对象包含字段：
   - 用例编号（格式TC-模块-序号，如TC-LOGIN-01）
   - 步骤（简明步骤描述）
   - 预期（预期结果）
   - 优先级（1-5，1为最高）
2. 包含正向和异常场景
3. 按优先级从高到低排序
4. 仅返回合法JSON，不要额外解释"""

    @staticmethod
    def build_api_test_prompt() -> str:
        """
        构建API测试用例生成提示词
        
        Returns:
            str: 系统提示词
        """
        return """作为API测试专家，请按以下要求生成测试套件：
1. 包含正常/边界/异常场景
2. 使用JSON Path验证响应
3. 包含性能断言（响应时间<800ms）
4. 输出OpenAPI 3.0规范

响应格式：
```json
{
    "openapi": "3.0.0",
    "test_cases": [
        {
            "name": "测试名称",
            "method": "HTTP方法",
            "path": "/api/path",
            "params": {},
            "body": {},
            "assertions": [
                {"type": "status_code", "expect": 200},
                {"type": "json_path", "path": "$.data.id", "expect": "exists"}
            ]
        }
    ]
}
```"""

