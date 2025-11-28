"""
知识库管理页面
"""
import streamlit as st

from core.document.parser import PDFParser
from data.knowledge_base import KnowledgeBase
from ui.components.display import render_knowledge_card


def render_knowledge_page():
    """渲染知识库管理页面"""
    
    knowledge_base = KnowledgeBase()
    pdf_parser = PDFParser()
    
    st.markdown("<h3>📤 上传知识文档</h3>", unsafe_allow_html=True)
    
    upload_col1, upload_col2 = st.columns([3, 1])
    
    with upload_col1:
        uploaded_file = st.file_uploader(
            "上传PDF文档（将被分割并存入知识库）",
            type="pdf"
        )
    
    with upload_col2:
        if uploaded_file is not None:
            if st.button("处理文档", type="primary", use_container_width=True):
                with st.spinner("正在处理PDF文档..."):
                    try:
                        segments, segment_count, page_count = pdf_parser.parse_uploaded_file(
                            uploaded_file
                        )
                        
                        if segments:
                            total_count = knowledge_base.save_segments(segments)
                            st.success(
                                f"✅ 文档处理完成！从 {page_count} 页中提取了 "
                                f"{segment_count} 个知识段落。"
                            )
                        else:
                            st.error("❌ 文档处理失败，未能提取有效内容")
                    except Exception as e:
                        st.error(f"❌ 文档处理失败：{str(e)}")
    
    # 显示知识库内容
    knowledge_df = knowledge_base.load()
    
    if not knowledge_df.empty:
        st.markdown("<h3>📚 知识库内容</h3>", unsafe_allow_html=True)
        
        docs = knowledge_base.get_documents()
        st.markdown(
            f"当前知识库包含 **{len(docs)}** 个文档，"
            f"共 **{len(knowledge_df)}** 个知识段落。"
        )
        
        # 文档选择
        selected_doc = st.selectbox(
            "选择要查看的文档",
            ["所有文档"] + docs
        )
        
        if selected_doc == "所有文档":
            display_df = knowledge_df
        else:
            display_df = knowledge_base.get_segments_by_document(selected_doc)
        
        # 显示知识片段
        for _, row in display_df.head(20).iterrows():
            render_knowledge_card(
                document=row['document_name'],
                page=row['page_num'],
                content=row['content']
            )
        
        if len(display_df) > 20:
            st.info(f"仅显示前20条记录，共 {len(display_df)} 条")
        
        # 管理操作
        st.divider()
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("🗑️ 清空知识库", type="secondary"):
                knowledge_base.clear()
                st.success("知识库已清空")
                st.rerun()
    else:
        st.info("📝 知识库为空，请上传PDF文档来构建知识库")

