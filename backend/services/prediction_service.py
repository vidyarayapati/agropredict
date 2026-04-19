import httpx
from config import settings
from database import get_db
from datetime import datetime

async def call_ml_api(inputs: dict) -> dict:
    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(
            f"{settings.ML_API_URL}/predict", json=inputs)
        resp.raise_for_status()
        return resp.json()


async def save_prediction(user_id: str, inputs: dict,
                          result: dict, location: dict = None):
    db = get_db()
    doc = {
        "user_id": user_id,
        "inputs": inputs,
        "result": result,
        "location": location or {},
        "created_at": datetime.utcnow()
    }
    res = await db.predictions.insert_one(doc)
    return str(res.inserted_id)


async def get_user_predictions(user_id: str,
                               page: int = 1,
                               per_page: int = 10):
    db = get_db()
    skip = (page - 1) * per_page
    cursor = db.predictions.find(
        {"user_id": user_id}
    ).sort("created_at", -1).skip(skip).limit(per_page)
    docs = await cursor.to_list(length=per_page)
    total = await db.predictions.count_documents(
        {"user_id": user_id})
    for doc in docs:
        doc["id"] = str(doc.pop("_id"))
    return {"predictions": docs, "total": total,
            "page": page, "per_page": per_page}
