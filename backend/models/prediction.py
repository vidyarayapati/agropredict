from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PredictionInputs(BaseModel):
    crop_type: str
    soil_type: str
    rainfall_mm: float
    temperature_c: float
    humidity_pct: float
    nitrogen: float
    phosphorus: float
    potassium: float
    season: str
    area_hectares: float


class PredictionResult(BaseModel):
    predicted_yield: float
    confidence_score: float
    quality_grade: str
    suggestions: list[str]
    feature_importances: dict[str, float]
    regional_avg_yield: float


class PredictionRecord(BaseModel):
    id: Optional[str] = None
    user_id: str
    inputs: PredictionInputs
    result: PredictionResult
    location: Optional[dict] = None
    created_at: Optional[datetime] = None


class PredictionOut(PredictionRecord):
    pass
