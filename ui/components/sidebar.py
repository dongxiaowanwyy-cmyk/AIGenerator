"""
侧边栏组件
"""
import streamlit as st
from generators.test_case_generator import TestCaseGenerator


def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        st.markdown("### 🔧 系统设置")
        
        # API连接测试
        if st.button("测试API连接", use_container_width=True):
            with st.spinner("测试API连接中..."):
                generator = TestCaseGenerator()
                if generator.test_connection():
                    st.success("✅ API连接正常！")
                else:
                    st.error("❌ API连接失败，请检查密钥和网络")
        
        st.divider()
        
        # 使用说明
        with st.expander("📖 使用说明"):
            st.markdown("""
            **1. 配置API密钥**
            - 在 `.streamlit/secrets.toml` 中设置 `DEEPSEEK_API_KEY`
            - 或设置环境变量 `DEEPSEEK_API_KEY`
            
            **2. 上传知识文档**
            - 支持PDF格式
            - 系统会自动分段并建立索引
            
            **3. 生成测试用例**
            - 输入需求描述
            - 选择是否使用知识库增强
            - 点击生成按钮
            """)
        
        st.divider()
        
        # 版本信息
        st.caption("AI测试小秘书 v2.0")
        st.caption("Powered by LLM + RAG")

