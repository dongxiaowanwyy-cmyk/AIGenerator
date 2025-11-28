"""
提示词模板模块
管理各种场景的提示词模板
"""
from typing import List, Dict, Optional


class PromptBuilder:
    """提示词构建器"""
    
    @staticmethod
    def build_basic_prompt() -> str:
        """
        构建基础测试用例生成提示词
        根据需求自动生成完备的测试用例，不限制数量
            
        Returns:
            str: 系统提示词
        """
        return """你是一名资深测试专家，请为以下需求生成**详细完备**的测试用例。

【核心原则】
- 不限制用例数量，根据需求复杂度自动判断需要多少测试用例
- 确保测试覆盖全面，不遗漏任何测试场景
- 每个功能点都要有充分的测试覆盖

【测试覆盖要求】
1. **正向场景**：所有正常业务流程和功能验证
2. **边界值测试**：最大值、最小值、临界值、空值
3. **异常场景**：错误输入、非法操作、异常状态
4. **兼容性场景**：不同环境、不同配置的适配
5. **安全性测试**：权限验证、数据安全、注入防护
6. **性能相关**：并发、超时、大数据量处理
7. **用户体验**：交互流程、提示信息、界面显示

【输出格式】
JSON数组，每个对象包含：
- 用例编号：格式 TC-模块-序号（如 TC-LOGIN-01）
- 测试场景：属于哪类测试（正向/边界/异常/安全/性能等）
- 步骤：详细的操作步骤描述
- 测试数据：具体的输入数据示例
- 预期：预期结果的详细描述
- 优先级：1-5（1最高，核心功能为1，边缘场景为4-5）

【重要提醒】
- 按优先级从高到低排序
- 仅返回合法JSON数组，不要额外解释
- 用例要具体可执行，避免笼统描述"""

    @staticmethod
    def build_enhanced_prompt(
        history_cases: Optional[List] = None,
        knowledge_segments: Optional[List[Dict]] = None
    ) -> str:
        """
        构建增强版测试用例生成提示词
        
        Args:
            history_cases: 历史用例列表
            knowledge_segments: 知识片段列表
            
        Returns:
            str: 系统提示词
        """
        # 构建历史用例上下文
        context = ""
        if history_cases:
            context = "【历史用例参考】\n" + "\n".join([
                f"用例{idx + 1}: {case}"
                for idx, case in enumerate(history_cases)
            ]) + "\n"
        
        # 构建知识库上下文
        knowledge_context = ""
        if knowledge_segments and len(knowledge_segments) > 0:
            knowledge_items = [
                f"• 文档《{item['document']}》第{item['page']}页：\n  {item['content']}"
                for item in knowledge_segments
            ]
            knowledge_context = "【领域知识参考】\n" + "\n\n".join(knowledge_items) + "\n"
        
        return f"""你是一名资深测试专家，请基于以下参考资料，生成**详细完备**的测试用例。

{context}
{knowledge_context}

【核心原则】
- 不限制用例数量，根据需求复杂度自动判断需要多少测试用例
- 充分利用历史用例和知识库中的业务规则
- 确保测试覆盖全面，不遗漏任何测试场景

【测试覆盖要求】
1. **正向场景**：所有正常业务流程和功能验证
2. **边界值测试**：最大值、最小值、临界值、空值
3. **异常场景**：错误输入、非法操作、异常状态
4. **业务规则验证**：基于知识库中的业务规则设计用例
5. **兼容性场景**：不同环境、不同配置的适配
6. **安全性测试**：权限验证、数据安全、注入防护
7. **性能相关**：并发、超时、大数据量处理
8. **用户体验**：交互流程、提示信息、界面显示

【输出格式】
JSON数组，每个对象包含：
- 用例编号：格式 TC-模块-序号（如 TC-LOGIN-01）
- 测试场景：属于哪类测试（正向/边界/异常/业务规则/安全/性能等）
- 步骤：详细的操作步骤描述
- 测试数据：具体的输入数据示例
- 预期：预期结果的详细描述
- 优先级：1-5（1最高，核心功能为1，边缘场景为4-5）

【重要提醒】
- 按优先级从高到低排序
- 仅返回合法JSON数组，不要额外解释
- 用例要具体可执行，避免笼统描述
- 参考历史用例的风格，但要生成新的测试场景"""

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

