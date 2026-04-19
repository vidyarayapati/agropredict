import streamlit as st

from utils.auth import clear_session, get_user, is_authenticated
from utils.i18n import t


def render_navbar():
    col1, col2, col3 = st.columns([2, 4, 2])
    with col1:
        st.markdown(
            f"## 🌿 {t('app_title')}",
            unsafe_allow_html=True,
        )
    nav_pages = [
        ("🏠", t("nav_home"), "pages/1_Landing.py"),
        ("🔮", t("nav_predict"), "pages/2_Predict.py"),
        ("📊", t("nav_dashboard"), "pages/3_Dashboard.py"),
        ("🗺️", t("nav_map"), "pages/4_Map.py"),
    ]
    with col2:
        cols = st.columns(4)
        for i, (col, (emoji, label, path)) in enumerate(zip(cols, nav_pages)):
            with col:
                if st.button(f"{emoji} {label}", key=f"nav_{i}",
                             use_container_width=True):
                    st.switch_page(path)
    with col3:
        lang_col, auth_col = st.columns(2)
        with lang_col:
            lang = st.selectbox(
                "",
                ["EN", "తె"],
                key="lang_select",
                label_visibility="collapsed",
            )
            st.session_state["lang"] = "en" if lang == "EN" else "te"
        with auth_col:
            if is_authenticated():
                user = get_user()
                first = (user.get("name") or "User").split()[0]
                if st.button(f"👤 {first}", help=t("logout")):
                    clear_session()
                    st.rerun()
            else:
                if st.button(t("login"), type="primary"):
                    st.session_state["show_auth"] = True
    st.divider()
