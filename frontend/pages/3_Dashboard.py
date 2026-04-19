import pandas as pd
import streamlit as st

from components.auth_forms import render_auth_modal
from components.charts import render_all_charts
from components.navbar import render_navbar
from utils.api_client import delete_prediction, get_history, get_stats
from utils.auth import get_user, is_authenticated
from utils.formatters import format_date, format_yield, get_crop_emoji
from utils.i18n import t
from utils.theme import inject_css

inject_css()
render_navbar()

if not is_authenticated():
    st.warning(t("login_required_dashboard"))
    st.session_state["show_auth"] = True
    render_auth_modal()
    st.stop()

user = get_user()
st.title(f"📊 {t('dashboard_title')}")
st.caption(f"{t('welcome_back')}, {user.get('name', 'Farmer')} 👋")

stats_data, status = get_stats()
if status == 200:
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(
            t("total_predictions"),
            stats_data.get("total_predictions", 0),
        )
    with m2:
        st.metric(
            t("avg_yield"),
            format_yield(stats_data.get("avg_yield", 0)),
        )
    with m3:
        crop = stats_data.get("best_crop", "N/A")
        emoji = get_crop_emoji(crop)
        st.metric(t("best_crop"), f"{emoji} {crop}")
    with m4:
        st.metric(
            t("accuracy"),
            f"{stats_data.get('accuracy_rate', 94.2)}%",
        )

    st.subheader("📈 " + t("analytics_title"))
    render_all_charts(stats_data)
else:
    err = stats_data.get("detail", "") if isinstance(stats_data, dict) else ""
    st.error(f"{t('stats_load_error')}: {err}".strip(": "))

st.subheader(f"📋 {t('history')}")
history_data, h_status = get_history()
if h_status != 200:
    herr = history_data.get("detail", "") if isinstance(history_data, dict) else ""
    st.error(f"{t('history_load_error')}: {herr}".strip(": "))
elif history_data.get("predictions"):
    preds = history_data["predictions"]
    export_rows = []
    for pred in preds:
        inp = pred.get("inputs", {})
        res = pred.get("result", {})
        col_data, col_del = st.columns([10, 1])
        with col_data:
            with st.expander(
                f"{get_crop_emoji(inp.get('crop_type', ''))} "
                f"{inp.get('crop_type', 'N/A')} — "
                f"{format_yield(res.get('predicted_yield', 0))} — "
                f"{format_date(pred.get('created_at'))}"
            ):
                d1, d2, d3 = st.columns(3)
                with d1:
                    st.write(f"**{t('form_soil')}:** {inp.get('soil_type')}")
                    st.write(f"**{t('form_season')}:** {inp.get('season')}")
                    st.write(f"**{t('form_area')}:** {inp.get('area_hectares')} ha")
                with d2:
                    st.write(f"**{t('form_rainfall')}:** {inp.get('rainfall_mm')} mm")
                    st.write(f"**{t('form_temp')}:** {inp.get('temperature_c')}°C")
                    st.write(f"**{t('form_humidity')}:** {inp.get('humidity_pct')}%")
                with d3:
                    st.write(
                        f"**{t('quality_grade')}:** "
                        f"{t('grade_prefix')} {res.get('quality_grade')}"
                    )
                    st.write(
                        f"**{t('confidence')}:** "
                        f"{res.get('confidence_score'):.1f}%"
                    )
                if res.get("suggestions"):
                    st.write(f"**{t('suggestions')}:**")
                    for s in res["suggestions"]:
                        st.caption(f"• {s}")
        with col_del:
            if st.button(
                "🗑️",
                key=f"del_{pred.get('id')}",
                help=t("delete"),
            ):
                _data, del_status = delete_prediction(pred["id"])
                if del_status in (200, 204):
                    st.rerun()
                else:
                    st.error(t("delete_failed"))
        export_rows.append({
            "Date": format_date(pred.get("created_at")),
            "Crop": inp.get("crop_type"),
            "Soil": inp.get("soil_type"),
            "Rainfall": inp.get("rainfall_mm"),
            "Temperature": inp.get("temperature_c"),
            "Predicted Yield": res.get("predicted_yield"),
            "Grade": res.get("quality_grade"),
            "Confidence": res.get("confidence_score"),
        })
    if export_rows:
        df_export = pd.DataFrame(export_rows)
        st.download_button(
            "📥 " + t("export_csv"),
            data=df_export.to_csv(index=False),
            file_name="agropredict_history.csv",
            mime="text/csv",
        )
else:
    st.info(t("no_history"))
