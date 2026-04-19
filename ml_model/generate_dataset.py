"""
Generate 520 correlated rows for crop yield modeling (stdlib CSV, no pandas).
Yield is driven by crop-specific climate windows, nutrients, soil, and noise.
"""
import csv
import math
import os
import random

random.seed(42)

CROPS = [
    "Rice", "Wheat", "Cotton", "Sugarcane", "Maize",
    "Soybean", "Tomato", "Potato", "Groundnut", "Jowar",
]
SOILS = ["Alluvial", "Black", "Red", "Laterite", "Sandy", "Loamy", "Clay"]
SEASONS = ["Kharif", "Rabi", "Zaid"]

CROP_IDEALS = {
    "Rice": {"rain": 1400, "temp": 26, "hum": 80, "yield_lo": 2.5, "yield_hi": 6.0},
    "Wheat": {"rain": 500, "temp": 17, "hum": 50, "yield_lo": 2.0, "yield_hi": 5.0},
    "Cotton": {"rain": 750, "temp": 32, "hum": 55, "yield_lo": 1.0, "yield_hi": 3.5},
    "Sugarcane": {"rain": 2000, "temp": 28, "hum": 72, "yield_lo": 40.0, "yield_hi": 80.0},
    "Maize": {"rain": 650, "temp": 22, "hum": 65, "yield_lo": 2.0, "yield_hi": 5.5},
    "Soybean": {"rain": 600, "temp": 23, "hum": 55, "yield_lo": 1.2, "yield_hi": 2.5},
    "Tomato": {"rain": 900, "temp": 27, "hum": 65, "yield_lo": 15.0, "yield_hi": 25.0},
    "Potato": {"rain": 750, "temp": 20, "hum": 65, "yield_lo": 15.0, "yield_hi": 30.0},
    "Groundnut": {"rain": 800, "temp": 29, "hum": 55, "yield_lo": 1.0, "yield_hi": 2.0},
    "Jowar": {"rain": 450, "temp": 28, "hum": 45, "yield_lo": 0.8, "yield_hi": 1.5},
}

CROP_RANGES = {
    "Rice": {"rainfall": (800, 2000), "temp": (20, 32), "humidity": (70, 90)},
    "Wheat": {"rainfall": (300, 700), "temp": (10, 25), "humidity": (30, 70)},
    "Cotton": {"rainfall": (500, 1000), "temp": (25, 40), "humidity": (40, 70)},
    "Sugarcane": {"rainfall": (1500, 2500), "temp": (20, 35), "humidity": (60, 85)},
    "Maize": {"rainfall": (400, 900), "temp": (15, 30), "humidity": (50, 80)},
    "Soybean": {"rainfall": (400, 800), "temp": (18, 28), "humidity": (40, 70)},
    "Tomato": {"rainfall": (600, 1200), "temp": (22, 32), "humidity": (50, 80)},
    "Potato": {"rainfall": (500, 1000), "temp": (15, 25), "humidity": (50, 80)},
    "Groundnut": {"rainfall": (600, 1000), "temp": (24, 35), "humidity": (40, 70)},
    "Jowar": {"rainfall": (300, 600), "temp": (20, 35), "humidity": (30, 60)},
}

SOIL_FACTOR = {
    "Alluvial": 1.06,
    "Black": 1.08,
    "Red": 0.97,
    "Laterite": 0.94,
    "Sandy": 0.92,
    "Loamy": 1.04,
    "Clay": 0.98,
}

SEASON_FACTOR = {"Kharif": 1.02, "Rabi": 1.0, "Zaid": 0.96}


def _climate_score(crop: str, rain: float, temp: float, hum: float) -> float:
    ideal = CROP_IDEALS[crop]
    dr = abs(rain - ideal["rain"]) / (ideal["rain"] + 1e-6)
    dt = abs(temp - ideal["temp"]) / 18.0
    dh = abs(hum - ideal["hum"]) / 50.0
    return math.exp(-(0.45 * dr + 0.35 * dt + 0.25 * dh))


def _yield_for_row(
    crop: str,
    soil: str,
    season: str,
    rain: float,
    temp: float,
    hum: float,
    n: float,
    p: float,
    k: float,
    area: float,
) -> float:
    lo = CROP_IDEALS[crop]["yield_lo"]
    hi = CROP_IDEALS[crop]["yield_hi"]
    mid = (lo + hi) / 2.0
    span = hi - lo

    climate = _climate_score(crop, rain, temp, hum)
    nutrient_idx = 0.35 * (n / 140.0) + 0.33 * (p / 145.0) + 0.32 * (k / 205.0)
    nutrient = 0.85 + 0.35 * nutrient_idx
    area_effect = 1.0 - 0.02 * min(1.0, max(0.0, (2.0 - area) / 2.0))

    y = mid + span * (climate - 0.55) * 0.9
    y *= nutrient * SOIL_FACTOR[soil] * SEASON_FACTOR[season] * area_effect
    y *= random.lognormvariate(0.0, 0.045)
    y += random.gauss(0, 0.04 * span)
    return max(lo * 0.55, min(hi * 1.15, y))


def main():
    os.makedirs("data", exist_ok=True)
    out_path = os.path.join("data", "crop_yield_dataset.csv")
    fieldnames = [
        "crop_type",
        "soil_type",
        "rainfall_mm",
        "temperature_c",
        "humidity_pct",
        "nitrogen",
        "phosphorus",
        "potassium",
        "season",
        "area_hectares",
        "yield_tons_per_hectare",
    ]
    rows = []
    for _ in range(520):
        crop = random.choice(CROPS)
        soil = random.choice(SOILS)
        season = random.choice(SEASONS)
        r = CROP_RANGES[crop]
        rainfall = random.uniform(*r["rainfall"])
        temperature = random.uniform(*r["temp"])
        humidity = random.uniform(*r["humidity"])
        nitrogen = random.uniform(20, 135)
        phosphorus = random.uniform(15, 130)
        potassium = random.uniform(20, 195)
        area_hectares = random.uniform(0.5, 500.0)
        yield_val = _yield_for_row(
            crop,
            soil,
            season,
            rainfall,
            temperature,
            humidity,
            nitrogen,
            phosphorus,
            potassium,
            area_hectares,
        )
        rows.append(
            {
                "crop_type": crop,
                "soil_type": soil,
                "rainfall_mm": round(rainfall, 1),
                "temperature_c": round(temperature, 1),
                "humidity_pct": round(humidity, 1),
                "nitrogen": round(nitrogen, 1),
                "phosphorus": round(phosphorus, 1),
                "potassium": round(potassium, 1),
                "season": season,
                "area_hectares": round(area_hectares, 1),
                "yield_tons_per_hectare": round(yield_val, 2),
            }
        )

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    print(f"Generated {len(rows)} rows in {out_path}")


if __name__ == "__main__":
    main()
