"""Face Composer — điểm vào ứng dụng. Chạy: streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Face Composer | Photo Studio", page_icon="✨", layout="wide",
                   initial_sidebar_state="expanded")

from ui.styles import inject_css  # noqa: E402
from ui.components import sidebar_status  # noqa: E402
from views import analysis, guide, studio  # noqa: E402

inject_css()
pages = [
    st.Page(studio.render, title="Studio ghép ảnh", icon="✨", url_path="studio", default=True),
    st.Page(analysis.render, title="Phân tích ảnh", icon="🧩", url_path="phan-tich"),
    st.Page(guide.render, title="Hướng dẫn & quy tắc", icon="📘", url_path="huong-dan"),
]
navigation = st.navigation(pages)
sidebar_status()
navigation.run()
