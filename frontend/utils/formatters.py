def format_yield(value: float) -> str:
    return f"{value:.2f} tons/ha"


def format_confidence(score: float) -> str:
    return f"{score:.1f}%"


def get_grade_color(grade: str) -> str:
    return {"A": "#4ade80", "B": "#f59e0b", "C": "#ef4444"}.get(grade, "#fff")


def get_crop_emoji(crop: str) -> str:
    return {
        "Rice": "🌾", "Wheat": "🌿", "Cotton": "🌸",
        "Sugarcane": "🎋", "Maize": "🌽", "Soybean": "🫘",
        "Tomato": "🍅", "Potato": "🥔", "Groundnut": "🥜",
        "Jowar": "🌾"
    }.get(crop, "🌱")


def format_date(dt) -> str:
    if dt is None:
        return "N/A"
    from datetime import datetime
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt)
    return dt.strftime("%d %b %Y, %I:%M %p")
