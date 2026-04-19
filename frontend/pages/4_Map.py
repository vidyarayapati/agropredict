import streamlit as st
from streamlit_folium import st_folium

from components.map_view import render_map
from components.navbar import render_navbar
from utils.i18n import t
from utils.theme import inject_css

inject_css()
render_navbar()
st.title(f"🗺️ {t('map_title')}")
st.caption(t("map_caption"))

col_map, col_info = st.columns([3, 1])
with col_map:
    map_obj = render_map()
    st_folium(map_obj, height=520, use_container_width=True)

with col_info:
    st.subheader("🏆 " + t("map_top_regions"))
    top_states = [
        ("West Bengal", "🌾 Rice", "5.1 t/ha"),
        ("Andhra Pradesh", "🌾 Rice", "4.8 t/ha"),
        ("Punjab", "🌿 Wheat", "4.5 t/ha"),
        ("Tamil Nadu", "🌾 Rice", "4.2 t/ha"),
        ("Uttar Pradesh", "🌿 Wheat", "3.8 t/ha"),
    ]
    for state, crop, yld in top_states:
        st.markdown(
            f"""
        <div style='background:#0f1f10;border:1px solid #1a3a1c;
                    border-radius:10px;padding:10px;
                    margin-bottom:8px;font-size:13px'>
            <b style='color:#4ade80'>{state}</b><br>
            {crop}<br>
            <span style='color:#f0fdf4;font-weight:500'>{yld}</span>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.subheader("ℹ️ " + t("map_how_to_use"))
    st.caption(
        f"• {t('map_how_bullet1')}\n"
        f"• {t('map_how_bullet2')}\n"
        f"• {t('map_how_bullet3')}"
    )
