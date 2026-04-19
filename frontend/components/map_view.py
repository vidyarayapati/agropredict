import folium

from utils.i18n import t

INDIA_STATES = [
    {"name": "Andhra Pradesh", "lat": 15.9129, "lng": 79.7400,
     "crop": "Rice", "yield": 4.8, "rain": 975},
    {"name": "Punjab", "lat": 31.1471, "lng": 75.3412,
     "crop": "Wheat", "yield": 4.5, "rain": 649},
    {"name": "Maharashtra", "lat": 19.7515, "lng": 75.7139,
     "crop": "Cotton", "yield": 2.1, "rain": 1083},
    {"name": "Uttar Pradesh", "lat": 26.8467, "lng": 80.9462,
     "crop": "Wheat", "yield": 3.8, "rain": 894},
    {"name": "Madhya Pradesh", "lat": 22.9734, "lng": 78.6569,
     "crop": "Soybean", "yield": 1.8, "rain": 1017},
    {"name": "Karnataka", "lat": 15.3173, "lng": 75.7139,
     "crop": "Maize", "yield": 3.5, "rain": 1248},
    {"name": "Tamil Nadu", "lat": 11.1271, "lng": 78.6569,
     "crop": "Rice", "yield": 4.2, "rain": 945},
    {"name": "Gujarat", "lat": 22.2587, "lng": 71.1924,
     "crop": "Groundnut", "yield": 1.6, "rain": 820},
    {"name": "West Bengal", "lat": 22.9868, "lng": 87.8550,
     "crop": "Rice", "yield": 5.1, "rain": 1582},
    {"name": "Rajasthan", "lat": 27.0238, "lng": 74.2179,
     "crop": "Jowar", "yield": 1.1, "rain": 313},
]


def get_yield_color(yield_val: float) -> str:
    if yield_val >= 4.0:
        return "#16a34a"
    if yield_val >= 2.5:
        return "#f59e0b"
    return "#ef4444"


def render_map():
    m = folium.Map(
        location=[20.5937, 78.9629],
        zoom_start=5,
        tiles="CartoDB dark_matter",
    )
    for state in INDIA_STATES:
        color = get_yield_color(state["yield"])
        popup_html = f"""
                <div style='background:#0f1f10;color:#f0fdf4;
                            padding:10px;border-radius:8px;
                            min-width:160px;font-family:sans-serif'>
                    <b style='color:#4ade80'>{state['name']}</b><br>
                    🌾 {t('map_popup_top_crop')}: {state['crop']}<br>
                    📊 {t('map_popup_avg_yield')}: {state['yield']} t/ha<br>
                    🌧️ {t('map_popup_rainfall')}: {state['rain']} mm
                </div>
            """
        folium.CircleMarker(
            location=[state["lat"], state["lng"]],
            radius=state["yield"] * 4,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.7,
            popup=folium.Popup(popup_html, max_width=200),
            tooltip=folium.Tooltip(
                f"{state['name']} — {state['yield']} t/ha",
            ),
        ).add_to(m)
    legend_html = f"""
    <div style='position:fixed;bottom:20px;left:20px;
                background:#0f1f10;border:1px solid #1a3a1c;
                border-radius:10px;padding:12px;z-index:1000;
                color:#f0fdf4;font-size:13px'>
        <b>{t('map_yield_legend_title')}</b><br>
        🟢 {t('map_yield_high')}<br>
        🟡 {t('map_yield_med')}<br>
        🔴 {t('map_yield_low')}
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))
    return m
