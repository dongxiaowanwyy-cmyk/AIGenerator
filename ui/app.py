"""
Streamlit应用主模块
"""
import streamlit as st

from config.settings import get_settings
from ui.styles import apply_styles
from ui.components.sidebar import render_sidebar
from ui.pages.test_case_page import render_test_case_page
from ui.pages.knowledge_page import render_knowledge_page


def run_app():
    """运行Streamlit应用"""
    settings = get_settings()
    
    # 页面配置
    st.set_page_config(
        page_title=settings.ui.page_title,
        layout=settings.ui.page_layout,
        page_icon="🤖"
    )
    
    # 应用样式
    apply_styles()
    
    # 标题
    st.title("💡 AI测试用例生成器（知识库增强版）")
    st.markdown(
        "<p style='color:#4B5563;'>上传专业文档，设计出更专业的测试用例</p>",
        unsafe_allow_html=True
    )
    
    # 侧边栏
    render_sidebar()
    
    # 主内容区 - 选项卡
    tab1, tab2 = st.tabs(["📝 生成测试用例", "📚 知识库管理"])
    
    with tab1:
        render_test_case_page()
    
    with tab2:
        render_knowledge_page()


if __name__ == "__main__":
    run_app()

