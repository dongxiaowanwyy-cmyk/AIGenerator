"""
展示组件模块
"""
from typing import List, Dict
import streamlit as st
import pandas as pd


def render_test_cases_table(test_cases: List[Dict]):
    """
    渲染测试用例表格
    
    Args:
        test_cases: 测试用例列表
    """
    if not test_cases:
        st.warning("⚠️ 未能生成测试用例")
        return
    
    st.subheader("🎯 生成的测试用例")
    df = pd.DataFrame(test_cases)
    st.dataframe(df, use_container_width=True)
    
    # 导出功能
    col1, col2 = st.columns([1, 4])
    with col1:
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 导出CSV",
            data=csv,
            file_name="test_cases.csv",
            mime="text/csv"
        )


def render_knowledge_card(document: str, page: int, content: str):
    """
    渲染知识片段卡片
    
    Args:
        document: 文档名称
        page: 页码
        content: 内容
    """
    st.markdown(f"""
    <div class="knowledge-card">
        <p style="margin:0; color: #6B7280; font-size: 0.8rem;">
            📄 {document} | 第{page}页
        </p>
        <p style="margin-top: 8px;">{content}</p>
    </div>
    """, unsafe_allow_html=True)


def render_reference_section(
    knowledge_segments: List[Dict] = None,
    similar_cases: List = None
):
    """
    渲染参考内容区域
    
    Args:
        knowledge_segments: 知识片段列表
        similar_cases: 相似用例列表
    """
    if knowledge_segments:
        with st.expander("📑 参考的领域知识", expanded=True):
            for segment in knowledge_segments:
                st.markdown(f"""
                <div class="quote-box">
                    <p><b>文档：</b>{segment['document']} (第{segment['page']}页)</p>
                    <p>{segment['content']}</p>
                </div>
                """, unsafe_allow_html=True)
    
    if similar_cases:
        with st.expander("👉 参考的历史用例", expanded=True):
            st.json(similar_cases)


def render_stats_box(knowledge_count: int, cases_count: int):
    """
    渲染统计信息框
    
    Args:
        knowledge_count: 知识片段数量
        cases_count: 历史用例数量
    """
    st.markdown(f"""
    <div class="info-box">
        <p><b>📊 知识库统计</b></p>
        <p>• 文档段落：{knowledge_count} 条</p>
        <p>• 历史用例：{cases_count} 条</p>
    </div>
    """, unsafe_allow_html=True)

