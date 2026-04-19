from pathlib import Path

import streamlit as st

from utils.theme import inject_css

st.set_page_config(
    page_title="AgroPredict",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()

_defaults = {
    "lang": "en",
    "is_authenticated": False,
    "show_auth": False,
    "token": None,
    "user": None,
    "last_result": None,
    "last_crop": None,
}
for _key, _val in _defaults.items():
    if _key not in st.session_state:
        st.session_state[_key] = _val

# Ensure Streamlit multipage still finds pages when launched from repo root
if not Path("pages").exists() and Path("frontend/pages").exists():
    import os
    os.chdir("frontend")

st.switch_page("pages/1_Landing.py")
