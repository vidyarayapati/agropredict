"""Load global Streamlit styles once per page."""
from pathlib import Path

import streamlit as st


def inject_css() -> None:
    css_path = Path(__file__).resolve().parent.parent / "assets" / "style.css"
    with open(css_path, encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
