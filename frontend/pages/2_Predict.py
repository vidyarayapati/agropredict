import streamlit as st

from components.auth_forms import render_auth_modal
from components.navbar import render_navbar
from components.prediction_form import render_prediction_form
from components.prediction_result import render_result
from utils.api_client import predict
from utils.auth import is_authenticated
from utils.i18n import t
from utils.theme import inject_css

inject_css()
render_navbar()
st.title(f"🔮 {t('predict_btn')}")

if not is_authenticated():
    st.warning(t("login_required_predict"))
    st.session_state["show_auth"] = True
    render_auth_modal()
    st.stop()

col_form, col_result = st.columns([1, 1], gap="large")

with col_form:
    form_data = render_prediction_form()
    if form_data:
        with st.spinner("🤖 " + t("ai_spinner")):
            result, status = predict(form_data)
        if status == 200:
            st.session_state["last_result"] = result
            st.session_state["last_crop"] = form_data["crop_type"]
        else:
            detail = result.get("detail", "Unknown error")
            st.error(f"{t('prediction_failed')}: {detail}")

with col_result:
    if st.session_state.get("last_result"):
        render_result(
            st.session_state["last_result"],
            st.session_state.get("last_crop", ""),
        )
    else:
        st.markdown(
            f"""
        <div style='text-align:center;padding:60px 20px;
                    color:#6b9e6e;'>
            <div style='font-size:64px;margin-bottom:16px'>🌾</div>
            <h3 style='color:#f0fdf4'>{t('ready_predict_title')}</h3>
            <p>{t('ready_predict_body')}</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
