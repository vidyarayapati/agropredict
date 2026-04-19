from pydantic import BaseModel, Field
from typing import Optional


class PredictionInput(BaseModel):
    crop_type: str
    soil_type: str
    rainfall_mm: float = Field(ge=0, le=3000)
    temperature_c: float = Field(ge=-5, le=55)
    humidity_pct: float = Field(ge=0, le=100)
    nitrogen: float = Field(ge=0, le=140)
    phosphorus: float = Field(ge=0, le=145)
    potassium: float = Field(ge=0, le=205)
    season: str
    area_hectares: float = Field(ge=0.1, le=10000)


class PredictionOutput(BaseModel):
    predicted_yield: float
    confidence_score: float
    quality_grade: str
    suggestions: list[str]
    feature_importances: dict[str, float]
    regional_avg_yield: float
