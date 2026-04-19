import streamlit as st
from utils.i18n import t

CROPS = ["Rice", "Wheat", "Cotton", "Sugarcane", "Maize",
         "Soybean", "Tomato", "Potato", "Groundnut", "Jowar"]
SOILS = ["Alluvial", "Black", "Red", "Laterite", "Sandy", "Loamy", "Clay"]
SEASONS = ["Kharif", "Rabi", "Zaid"]


def render_prediction_form() -> dict | None:
    st.subheader("🌱 " + t("form_details_sub"))
    with st.form("prediction_form"):
        col1, col2 = st.columns(2)
        with col1:
            crop_type = st.selectbox(t("form_crop"), CROPS)
            soil_type = st.selectbox(t("form_soil"), SOILS)
            season = st.selectbox(t("form_season"), SEASONS)
            area = st.number_input(
                t("form_area"), min_value=0.1,
                max_value=10000.0, value=2.0, step=0.1)
        with col2:
            rainfall = st.slider(
                t("form_rainfall"), 0, 3000, 800)
            temperature = st.slider(
                t("form_temp"), -5, 55, 28)
            humidity = st.slider(
                t("form_humidity"), 0, 100, 70)

        st.subheader("🧪 " + t("form_nutrients_sub"))
        n_col, p_col, k_col = st.columns(3)
        with n_col:
            nitrogen = st.slider(
                t("form_nitrogen"), 0, 140, 90)
        with p_col:
            phosphorus = st.slider(
                t("form_phosphorus"), 0, 145, 60)
        with k_col:
            potassium = st.slider(
                t("form_potassium"), 0, 205, 50)

        col_reset, col_submit = st.columns([1, 3])
        with col_submit:
            submitted = st.form_submit_button(
                f"🔮 {t('predict_btn')}",
                use_container_width=True, type="primary")
        with col_reset:
            reset = st.form_submit_button(
                "↺ " + t("reset"), use_container_width=True)

        if submitted:
            return {
                "crop_type": crop_type,
                "soil_type": soil_type,
                "rainfall_mm": float(rainfall),
                "temperature_c": float(temperature),
                "humidity_pct": float(humidity),
                "nitrogen": float(nitrogen),
                "phosphorus": float(phosphorus),
                "potassium": float(potassium),
                "season": season,
                "area_hectares": float(area)
            }
        if reset:
            st.rerun()
    return None
