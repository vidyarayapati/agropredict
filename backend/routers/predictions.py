from fastapi import APIRouter, Depends, HTTPException, Query
from models.prediction import PredictionInputs
from services.prediction_service import (
    call_ml_api, save_prediction, get_user_predictions)
from middleware.auth_middleware import get_current_user
from database import get_db
from bson import ObjectId

router = APIRouter(prefix="/api/predictions", tags=["predictions"])


@router.post("/predict")
async def predict(
    inputs: PredictionInputs,
    current_user=Depends(get_current_user)
):
    payload = inputs.model_dump()
    result = await call_ml_api(payload)
    prediction_id = await save_prediction(
        user_id=str(current_user["_id"]),
        inputs=payload,
        result=result)
    return {"prediction_id": prediction_id, **result}


@router.get("/history")
async def history(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=50),
    current_user=Depends(get_current_user)
):
    return await get_user_predictions(
        str(current_user["_id"]), page, per_page)


@router.get("/{prediction_id}")
async def get_one(
    prediction_id: str,
    current_user=Depends(get_current_user)
):
    db = get_db()
    doc = await db.predictions.find_one(
        {"_id": ObjectId(prediction_id),
         "user_id": str(current_user["_id"])})
    if not doc:
        raise HTTPException(404, "Prediction not found")
    doc["id"] = str(doc.pop("_id"))
    return doc


@router.delete("/{prediction_id}")
async def delete_one(
    prediction_id: str,
    current_user=Depends(get_current_user)
):
    db = get_db()
    result = await db.predictions.delete_one(
        {"_id": ObjectId(prediction_id),
         "user_id": str(current_user["_id"])})
    if result.deleted_count == 0:
        raise HTTPException(404, "Prediction not found")
    return {"message": "Deleted successfully"}
