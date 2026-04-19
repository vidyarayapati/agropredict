from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np
from schema import PredictionInput, PredictionOutput
from preprocess import transform, CATEGORICAL, NUMERIC

app = FastAPI(title="AgroPredict ML API")
app.add_middleware(CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

model = joblib.load("model/yield_model.pkl")
FEATURE_NAMES = CATEGORICAL + NUMERIC

REGIONAL_AVG = {
    "Rice": 3.8, "Wheat": 3.2, "Cotton": 2.1, "Sugarcane": 55.0,
    "Maize": 3.5, "Soybean": 1.8, "Tomato": 18.0, "Potato": 20.0,
    "Groundnut": 1.5, "Jowar": 1.2
}


def get_suggestions(inp: PredictionInput, predicted_yield: float) -> list[str]:
    suggestions = []
    if inp.nitrogen < 80:
        suggestions.append(
            f"Increase nitrogen by {int(80 - inp.nitrogen)}kg/ha "
            f"for an estimated 8-12% yield boost.")
    if inp.rainfall_mm < 500:
        suggestions.append(
            "Low rainfall detected. Consider drip irrigation "
            "to compensate for moisture deficit.")
    if inp.humidity_pct < 50:
        suggestions.append(
            "Humidity is below optimal. Mulching can help "
            "retain soil moisture and improve yield.")
    if inp.phosphorus < 50:
        suggestions.append(
            f"Phosphorus levels are low. Apply DAP fertilizer "
            f"to bring levels above 50kg/ha.")
    season_windows = {
        "Kharif": "October – November",
        "Rabi": "March – April",
        "Zaid": "June – July"
    }
    window = season_windows.get(inp.season, "as per local conditions")
    suggestions.append(
        f"Optimal harvest window for {inp.crop_type} "
        f"in {inp.season} season: {window}.")
    return suggestions[:3]


def get_confidence(inp_df, n_trees=200) -> float:
    preds = np.array([tree.predict(inp_df) for tree in model.estimators_])
    mean = preds.mean()
    std = preds.std()
    confidence = max(0, min(100, (1 - std / (mean + 1e-6)) * 100))
    return round(float(confidence), 2)


@app.post("/predict", response_model=PredictionOutput)
def predict(inp: PredictionInput):
    try:
        inp_df = transform(inp.model_dump())
        predicted = float(model.predict(inp_df)[0])
        confidence = get_confidence(inp_df)
        regional_avg = REGIONAL_AVG.get(inp.crop_type, 3.0)
        if predicted >= regional_avg * 1.1:
            grade = "A"
        elif predicted >= regional_avg * 0.9:
            grade = "B"
        else:
            grade = "C"
        importances = dict(zip(
            FEATURE_NAMES,
            [round(v*100, 2) for v in model.feature_importances_]))
        suggestions = get_suggestions(inp, predicted)
        return PredictionOutput(
            predicted_yield=round(predicted, 2),
            confidence_score=confidence,
            quality_grade=grade,
            suggestions=suggestions,
            feature_importances=importances,
            regional_avg_yield=regional_avg)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/crops")
def get_crops():
    return {"crops": [
        "Rice", "Wheat", "Cotton", "Sugarcane", "Maize",
        "Soybean", "Tomato", "Potato", "Groundnut", "Jowar"]}


@app.get("/soils")
def get_soils():
    return {"soils": [
        "Alluvial", "Black", "Red", "Laterite", "Sandy", "Loamy", "Clay"]}


@app.get("/health")
def health():
    return {"status": "ok", "model": "RandomForestRegressor"}
