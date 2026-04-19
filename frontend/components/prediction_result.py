import streamlit as st
import plotly.graph_objects as go
from utils.i18n import t
from utils.formatters import format_confidence, format_yield, get_crop_emoji


def render_result(result: dict, crop_type: str):
    yield_val = result["predicted_yield"]
    confidence = result["confidence_score"]
    grade = result["quality_grade"]
    suggestions = result["suggestions"]
    regional_avg = result["regional_avg_yield"]
    importances = result["feature_importances"]
    emoji = get_crop_emoji(crop_type)

    st.success(f"✅ {t('prediction_complete')} {emoji} {crop_type}")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric(
            label=t("yield_result"),
            value=format_yield(yield_val),
            delta=f"{yield_val - regional_avg:+.2f} {t('delta_vs_regional')}",
        )
    with m2:
        st.metric(
            label=t("confidence"),
            value=format_confidence(confidence)
        )
    with m3:
        st.metric(
            label=t("quality_grade"),
            value=f"{t('grade_prefix')} {grade}",
        )

    col_gauge, col_compare = st.columns(2)
    with col_gauge:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=confidence,
            title={"text": t("confidence"),
                   "font": {"color": "#f0fdf4"}},
            gauge={
                "axis": {"range": [0, 100],
                         "tickcolor": "#6b9e6e"},
                "bar": {"color": "#16a34a"},
                "bgcolor": "#0f1f10",
                "bordercolor": "#1a3a1c",
                "steps": [
                    {"range": [0, 50], "color": "#1a0f0f"},
                    {"range": [50, 75], "color": "#1a1a0f"},
                    {"range": [75, 100], "color": "#0f1f10"}
                ]
            },
            number={"suffix": "%", "font": {"color": "#4ade80"}}
        ))
        fig.update_layout(
            paper_bgcolor="#0a0f0a", height=220,
            font={"color": "#f0fdf4"},
            margin=dict(l=20, r=20, t=40, b=10))
        st.plotly_chart(fig, use_container_width=True)

    with col_compare:
        fig2 = go.Figure(go.Bar(
            x=[regional_avg, yield_val],
            y=[t("bar_regional_avg"), t("bar_your_prediction")],
            orientation="h",
            marker_color=["#1a3a1c", "#16a34a"],
            text=[f"{regional_avg:.2f}", f"{yield_val:.2f}"],
            textposition="auto"
        ))
        fig2.update_layout(
            paper_bgcolor="#0a0f0a",
            plot_bgcolor="#0a0f0a",
            font={"color": "#f0fdf4"},
            height=220,
            margin=dict(l=10, r=10, t=30, b=10),
            xaxis={"gridcolor": "#1a3a1c"},
            yaxis={"gridcolor": "#1a3a1c"}
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader(f"💡 {t('suggestions')}")
    icons = ["💧", "🌱", "📅"]
    for icon, suggestion in zip(icons, suggestions):
        st.info(f"{icon} {suggestion}")

    with st.expander(f"📊 {t('feature_importance_expander')}"):
        top_features = sorted(
            importances.items(), key=lambda x: x[1], reverse=True)[:6]
        labels = [f[0].replace("_", " ").title() for f in top_features]
        values = [f[1] for f in top_features]
        fig3 = go.Figure(go.Bar(
            x=values, y=labels, orientation="h",
            marker_color="#16a34a"))
        fig3.update_layout(
            paper_bgcolor="#0a0f0a",
            plot_bgcolor="#0a0f0a",
            font={"color": "#f0fdf4"},
            height=280,
            margin=dict(l=10, r=10, t=20, b=10),
            xaxis={
                "gridcolor": "#1a3a1c",
                "title": t("chart_importance_axis"),
            },
            yaxis={"gridcolor": "#1a3a1c"})
        st.plotly_chart(fig3, use_container_width=True)
