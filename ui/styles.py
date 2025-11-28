"""
UI样式模块
定义Streamlit应用的样式
"""
import streamlit as st


def apply_styles():
    """应用自定义样式"""
    st.markdown("""
    <style>
        /* 主容器样式 */
        .main .block-container {
            padding-top: 2rem;
            position: relative;
        }

        /* 标题样式 */
        h1, h2, h3 {
            color: #1E3A8A;
        }

        /* 卡片样式 */
        .css-card {
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 15px;
            background-color: white;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }

        /* 上传区域样式 */
        .upload-section {
            border: 2px dashed #3B82F6;
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            margin-bottom: 20px;
            background-color: #F3F4F6;
        }

        /* 信息框样式 */
        .info-box {
            background-color: #E0F2FE;
            padding: 10px 15px;
            border-radius: 6px;
            margin-bottom: 15px;
        }

        /* 成功框样式 */
        .success-box {
            background-color: #D1FAE5;
            padding: 10px 15px;
            border-radius: 6px;
            margin-bottom: 15px;
        }
        
        /* 知识片段卡片 */
        .knowledge-card {
            margin-bottom: 10px;
            padding: 15px;
            border-radius: 8px;
            background-color: #F8FAFC;
            border: 1px solid #E2E8F0;
        }
        
        /* 引用框 */
        .quote-box {
            margin-bottom: 10px;
            padding: 10px;
            border-left: 3px solid #3B82F6;
            background-color: #F3F4F6;
        }
    </style>
    """, unsafe_allow_html=True)

    # 背景装饰
    st.markdown("""
    <div style="
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        z-index: -2;
        pointer-events: none;
        background-image: repeating-linear-gradient(
            45deg,
            rgba(180, 180, 180, 0.05),
            rgba(180, 180, 180, 0.05) 150px,
            rgba(180, 180, 180, 0.1) 150px,
            rgba(180, 180, 180, 0.1) 300px
        );
    "></div>
    """, unsafe_allow_html=True)

