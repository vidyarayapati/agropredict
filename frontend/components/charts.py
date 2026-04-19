import plotly.graph_objects as go
import streamlit as st

from utils.i18n import t

DARK = "#0a0f0a"
CARD = "#0f1f10"
GREEN = "#16a34a"
LIGHT = "#4ade80"
TEXT = "#f0fdf4"
MUTED = "#6b9e6e"
BORDER = "#1a3a1c"
LAYOUT = dict(
    paper_bgcolor=DARK,
    plot_bgcolor=DARK,
    font={"color": TEXT},
    margin=dict(l=10, r=10, t=40, b=10),
    xaxis={"gridcolor": BORDER},
    yaxis={"gridcolor": BORDER},
)


def yield_trend_chart(monthly_data: list):
    months = [
        f"{d['_id']['year']}-{d['_id']['month']:02d}" for d in monthly_data
    ]
    yields = [d["avg_yield"] for d in monthly_data]
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=months,
            y=yields,
            mode="lines+markers",
            name=t("chart_series_avg_yield"),
            line={"color": GREEN, "width": 2.5},
            marker={"size": 8, "color": LIGHT},
            fill="tozeroy",
            fillcolor="rgba(22,163,74,0.12)",
        )
    )
    fig.update_layout(
        **LAYOUT,
        title=f"📈 {t('chart_yield_trend')}",
        height=300,
    )
    return fig


def crop_comparison_chart(crop_stats: list):
    crops = [c["_id"] for c in crop_stats]
    yields = [c["avg_yield"] for c in crop_stats]
    colors = [GREEN if y == max(yields) else "#1a3a1c" for y in yields]
    fig = go.Figure(
        go.Bar(
            y=crops,
            x=yields,
            orientation="h",
            marker_color=colors,
            text=[f"{y:.2f}" for y in yields],
            textposition="outside",
            textfont={"color": TEXT},
        )
    )
    fig.update_layout(
        **LAYOUT,
        title=f"🌾 {t('chart_crop_compare')}",
        height=300,
        xaxis_title=t("chart_xaxis_avg_yield"),
    )
    return fig


def radar_chart(feature_importances: dict):
    top = sorted(
        feature_importances.items(), key=lambda x: x[1], reverse=True
    )[:7]
    labels = [k.replace("_", " ").title() for k, _v in top]
    values = [v for _k, v in top]
    fig = go.Figure(
        go.Scatterpolar(
            r=values + [values[0]],
            theta=labels + [labels[0]],
            fill="toself",
            fillcolor="rgba(22,163,74,0.2)",
            line={"color": GREEN, "width": 2},
        )
    )
    fig.update_layout(
        polar={
            "bgcolor": CARD,
            "radialaxis": {
                "gridcolor": BORDER,
                "linecolor": BORDER,
                "tickfont": {"color": MUTED},
            },
            "angularaxis": {
                "gridcolor": BORDER,
                "linecolor": BORDER,
                "tickfont": {"color": TEXT},
            },
        },
        paper_bgcolor=DARK,
        font={"color": TEXT},
        title=f"🔬 {t('chart_param_influence')}",
        height=320,
        margin=dict(l=30, r=30, t=50, b=30),
        showlegend=False,
    )
    return fig


def monthly_volume_chart(monthly_data: list):
    months = [
        f"{d['_id']['year']}-{d['_id']['month']:02d}" for d in monthly_data
    ]
    counts = [d["count"] for d in monthly_data]
    fig = go.Figure(
        go.Scatter(
            x=months,
            y=counts,
            fill="tozeroy",
            fillcolor="rgba(74,222,128,0.15)",
            line={"color": LIGHT, "width": 2},
            mode="lines+markers",
            marker={"size": 7, "color": GREEN},
        )
    )
    fig.update_layout(
        **LAYOUT,
        title=f"📅 {t('chart_monthly_volume')}",
        height=260,
        yaxis_title=t("chart_yaxis_predictions"),
    )
    return fig


def render_all_charts(stats: dict):
    col1, col2 = st.columns(2)
    with col1:
        if stats.get("monthly_trend"):
            st.plotly_chart(
                yield_trend_chart(stats["monthly_trend"]),
                use_container_width=True,
            )
        else:
            st.info(t("chart_make_more"))
    with col2:
        if stats.get("crop_breakdown"):
            st.plotly_chart(
                crop_comparison_chart(stats["crop_breakdown"]),
                use_container_width=True,
            )
        else:
            st.info(t("chart_different_crops"))
    col3, col4 = st.columns(2)
    with col3:
        if stats.get("monthly_trend"):
            st.plotly_chart(
                monthly_volume_chart(stats["monthly_trend"]),
                use_container_width=True,
            )
    with col4:
        last_result = st.session_state.get("last_result")
        if last_result and last_result.get("feature_importances"):
            st.plotly_chart(
                radar_chart(last_result["feature_importances"]),
                use_container_width=True,
            )
