import streamlit as st

from utils.api_client import login, signup
from utils.auth import save_session
from utils.i18n import t

STATES = [
    "Andhra Pradesh", "Telangana", "Punjab", "Maharashtra",
    "Uttar Pradesh", "Madhya Pradesh", "Karnataka",
    "Tamil Nadu", "Gujarat", "West Bengal", "Rajasthan", "Bihar",
]


def _detail_message(data: dict) -> str:
    d = data.get("detail")
    if d is None:
        return ""
    if isinstance(d, list):
        return "; ".join(str(x) for x in d)
    return str(d)


def render_auth_modal():
    if not st.session_state.get("show_auth", False):
        return
    with st.container():
        st.markdown("---")
        tab_login, tab_signup = st.tabs([t("login"), t("signup")])

        with tab_login:
            with st.form("login_form"):
                email = st.text_input(t("field_email"))
                password = st.text_input(t("field_password"), type="password")
                submitted = st.form_submit_button(
                    t("login"), use_container_width=True, type="primary")
                if submitted:
                    if email and password:
                        data, status = login(email, password)
                        if status == 200:
                            save_session(
                                data["access_token"], data["user"])
                            st.session_state["show_auth"] = False
                            st.success(t("login_success"))
                            st.rerun()
                        else:
                            msg = _detail_message(data) or t(
                                "invalid_credentials")
                            st.error(msg)
                    else:
                        st.warning(t("fill_all_fields"))

        with tab_signup:
            with st.form("signup_form"):
                name = st.text_input(t("field_name"))
                email = st.text_input(
                    t("field_email"), key="su_email")
                password = st.text_input(
                    t("field_password"),
                    type="password",
                    key="su_pass",
                )
                confirm = st.text_input(
                    t("field_confirm_password"),
                    type="password",
                )
                state = st.selectbox(t("field_state"), STATES)
                farm_size = st.number_input(
                    t("field_farm_size"), min_value=0.1, value=1.0)
                submitted = st.form_submit_button(
                    t("signup"), use_container_width=True, type="primary")
                if submitted:
                    if password != confirm:
                        st.error(t("passwords_mismatch"))
                    elif all([name, email, password, state]):
                        data, status = signup(
                            name, email, password, state, farm_size)
                        if status == 200:
                            save_session(
                                data["access_token"], data["user"])
                            st.session_state["show_auth"] = False
                            st.success(t("signup_success"))
                            st.rerun()
                        else:
                            msg = _detail_message(data) or t("signup_failed")
                            st.error(msg)
                    else:
                        st.warning(t("fill_all_fields"))
