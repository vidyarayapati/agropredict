import streamlit as st

from components.auth_forms import render_auth_modal
from components.navbar import render_navbar
from utils.i18n import t
from utils.theme import inject_css

inject_css()
render_navbar()

st.markdown(
    f"""
<div class="hero-section">
    <h1 class="hero-title">{t('hero_title')}</h1>
    <p class="hero-subtitle">{t('hero_subtitle')}</p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([1, 1, 1])
with c1:
    if st.button("🔮 " + t("predict_btn"), use_container_width=True, type="primary"):
        st.switch_page("pages/2_Predict.py")
with c2:
    if st.button("📊 " + t("dashboard_title"), use_container_width=True):
        st.switch_page("pages/3_Dashboard.py")
with c3:
    if st.button("🗺️ " + t("map_title"), use_container_width=True):
        st.switch_page("pages/4_Map.py")

st.markdown(
    f"""
<div style='margin:60px 0;text-align:center'>
    <h2 style='color:#4ade80;margin-bottom:32px'>📊 {t('key_stats')}</h2>
</div>
""",
    unsafe_allow_html=True,
)

m1, m2, m3 = st.columns(3)
with m1:
    st.metric(
        t("stat_accuracy_label"),
        "94.2%",
        t("stat_accuracy_delta"),
    )
with m2:
    st.metric(
        t("stat_farmers_label"),
        "12,000+",
        t("stat_farmers_delta"),
    )
with m3:
    st.metric(
        t("stat_crops_label"),
        "10",
        t("stat_crops_delta"),
    )

st.markdown(
    f"""
<div style='margin:60px 0;text-align:center'>
    <h2 style='color:#4ade80;margin-bottom:40px'>ℹ️ {t('how_it_works')}</h2>
</div>
""",
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
steps = [
    ("1", "📝", t("step1"), t("how_step1_desc")),
    ("2", "🤖", t("step2"), t("how_step2_desc")),
    ("3", "📊", t("step3"), t("how_step3_desc")),
]
for col, (_num, icon, title, desc) in zip([col1, col2, col3], steps):
    with col:
        st.markdown(
            f"""
    <div style='text-align:center'>
        <div class="step-circle">{_num}</div>
        <div style='font-size:28px;margin:8px 0'>{icon}</div>
        <h3 style='color:#4ade80'>{title}</h3>
        <p style='color:#6b9e6e;font-size:14px'>{desc}</p>
    </div>
    """,
            unsafe_allow_html=True,
        )

st.markdown("---")

st.markdown(
    f"""
<div style='margin:60px 0;text-align:center'>
    <h2 style='color:#4ade80;margin-bottom:40px'>🎯 {t('benefits')}</h2>
</div>
""",
    unsafe_allow_html=True,
)

benefits = [
    ("💰", t("ben_1_title"), t("ben_1_desc")),
    ("🌱", t("ben_2_title"), t("ben_2_desc")),
    ("📈", t("ben_3_title"), t("ben_3_desc")),
    ("⏰", t("ben_4_title"), t("ben_4_desc")),
    ("🛡️", t("ben_5_title"), t("ben_5_desc")),
    ("📊", t("ben_6_title"), t("ben_6_desc")),
]
bcol1, bcol2, bcol3 = st.columns(3)
for i, (icon, title, desc) in enumerate(benefits):
    col = [bcol1, bcol2, bcol3][i % 3]
    with col:
        st.markdown(
            f"""
        <div style='background:#0f1f10;border:1px solid #1a3a1c;
                    border-radius:16px;padding:24px;text-align:center;
                    margin-bottom:20px'>
            <div style='font-size:36px;margin-bottom:12px'>{icon}</div>
            <h4 style='color:#4ade80;margin-bottom:8px'>{title}</h4>
            <p style='color:#6b9e6e;font-size:13px'>{desc}</p>
        </div>
        """,
            unsafe_allow_html=True,
        )

st.markdown("---")

st.markdown(
    f"""
<div style='margin:60px 0;text-align:center'>
    <h2 style='color:#4ade80;margin-bottom:40px'>🌾 {t('testimonials')}</h2>
</div>
""",
    unsafe_allow_html=True,
)

tcol1, tcol2, tcol3 = st.columns(3)
testimonials = [
    {
        "quote": t("test_1_quote"),
        "author": t("test_1_author"),
        "region": t("test_1_region"),
    },
    {
        "quote": t("test_2_quote"),
        "author": t("test_2_author"),
        "region": t("test_2_region"),
    },
    {
        "quote": t("test_3_quote"),
        "author": t("test_3_author"),
        "region": t("test_3_region"),
    },
]
for col, testimonial in zip([tcol1, tcol2, tcol3], testimonials):
    with col:
        st.markdown(
            f"""
        <div style='background:#0f1f10;border:1px solid #1a3a1c;
                    border-radius:16px;padding:24px'>
            <p style='color:#f0fdf4;font-size:15px;font-style:italic;
                      margin-bottom:16px;line-height:1.6'>
                "{testimonial['quote']}"
            </p>
            <p style='color:#4ade80;font-weight:600;margin-bottom:4px'>
                {testimonial['author']}
            </p>
            <p style='color:#6b9e6e;font-size:12px'>{testimonial['region']}</p>
            <p style='color:#f59e0b;margin-top:8px'>⭐⭐⭐⭐⭐</p>
        </div>
        """,
            unsafe_allow_html=True,
        )

st.markdown("---")

st.markdown(
    f"""
<div style='text-align:center;padding:40px 20px;margin-top:60px'>
    <h3 style='color:#f0fdf4;margin-bottom:16px'>{t('footer_cta_title')}</h3>
    <p style='color:#6b9e6e;margin-bottom:24px'>
        {t('footer_cta_caption')}
    </p>
</div>
""",
    unsafe_allow_html=True,
)

f1, f2 = st.columns(2)
with f1:
    if st.button("🚀 " + t("btn_get_started"), use_container_width=True, type="primary"):
        st.session_state["show_auth"] = True
        st.rerun()
with f2:
    if st.button("📧 " + t("btn_learn_more"), use_container_width=True):
        st.info(t("learn_more_info"))

render_auth_modal()
