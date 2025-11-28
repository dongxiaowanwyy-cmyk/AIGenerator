"""
测试用例生成页面
"""
import streamlit as st
import pandas as pd

from generators.test_case_generator import TestCaseGenerator
from data.case_repository import CaseRepository
from data.knowledge_base import KnowledgeBase
from ui.components.display import (
    render_test_cases_table,
    render_reference_section,
    render_stats_box
)


def render_test_case_page():
    """渲染测试用例生成页面"""
    
    # 初始化数据
    case_repo = CaseRepository()
    knowledge_base = KnowledgeBase()
    generator = TestCaseGenerator(
        case_repository=case_repo,
        knowledge_base=knowledge_base
    )
    
    # 两列布局
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("<h3>输入需求描述</h3>", unsafe_allow_html=True)
        
        with st.form("generation_form"):
            user_input = st.text_area(
                "描述你的测试需求",
                height=150,
                placeholder="示例：购物车需支持添加商品、库存不足提示、批量删除"
            )
            
            col_btn1, col_btn2 = st.columns([1, 3])
            with col_btn1:
                submitted = st.form_submit_button(
                    "✨ 生成测试用例",
                    use_container_width=True
                )
            with col_btn2:
                use_knowledge = st.checkbox(
                    "使用知识库增强",
                    value=True,
                    help="勾选后将使用知识库和历史用例增强测试用例生成"
                )
    
    with col2:
        st.markdown("<h3>知识库状态</h3>", unsafe_allow_html=True)
        
        render_stats_box(
            knowledge_count=knowledge_base.count(),
            cases_count=case_repo.count()
        )
        
        with st.expander("如何获得更好的结果？"):
            st.markdown("""
            1. **上传领域文档**：在"知识库管理"选项卡上传相关PDF
            2. **描述需求细节**：越详细的需求描述越能获得精准的测试用例
            3. **迭代优化**：基于生成结果，调整需求描述再次生成
            """)
    
    # 处理表单提交
    if submitted and user_input:
        if use_knowledge:
            with st.spinner("🔍 正在搜索相关知识..."):
                pass  # 这里只是显示状态
            
            with st.spinner("🤖 AI正在生成增强测试用例..."):
                result = generator.generate(
                    requirement=user_input,
                    use_enhancement=True
                )
            
            if result.success:
                st.success("✅ 测试用例生成完成！(使用知识库增强)")
                
                # 显示参考内容
                render_reference_section(
                    knowledge_segments=result.knowledge_segments,
                    similar_cases=result.similar_cases
                )
            else:
                st.error(f"生成失败：{result.error_message}")
        else:
            with st.spinner("🤖 AI正在生成基础测试用例..."):
                result = generator.generate(
                    requirement=user_input,
                    use_enhancement=False
                )
            
            if result.success:
                st.success("✅ 测试用例生成完成！(仅使用原始需求)")
            else:
                st.error(f"生成失败：{result.error_message}")
        
        # 显示测试用例
        if result.success and result.test_cases:
            render_test_cases_table(result.test_cases)

