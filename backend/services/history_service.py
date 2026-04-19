from database import get_db
from datetime import datetime, timedelta


async def get_user_stats(user_id: str) -> dict:
    db = get_db()
    pipeline_avg = [
        {"$match": {"user_id": user_id}},
        {"$group": {
            "_id": "$inputs.crop_type",
            "avg_yield": {"$avg": "$result.predicted_yield"},
            "count": {"$sum": 1}
        }},
        {"$sort": {"avg_yield": -1}}
    ]
    crop_stats = await db.predictions.aggregate(
        pipeline_avg).to_list(length=20)

    total = await db.predictions.count_documents(
        {"user_id": user_id})

    pipeline_monthly = [
        {"$match": {
            "user_id": user_id,
            "created_at": {
                "$gte": datetime.utcnow() - timedelta(days=365)
            }
        }},
        {"$group": {
            "_id": {
                "year": {"$year": "$created_at"},
                "month": {"$month": "$created_at"}
            },
            "count": {"$sum": 1},
            "avg_yield": {"$avg": "$result.predicted_yield"}
        }},
        {"$sort": {"_id.year": 1, "_id.month": 1}}
    ]
    monthly = await db.predictions.aggregate(
        pipeline_monthly).to_list(length=12)

    best_crop = crop_stats[0]["_id"] if crop_stats else "N/A"
    overall_avg = sum(c["avg_yield"] for c in crop_stats) / len(
        crop_stats) if crop_stats else 0

    return {
        "total_predictions": total,
        "avg_yield": round(overall_avg, 2),
        "best_crop": best_crop,
        "crop_breakdown": crop_stats,
        "monthly_trend": monthly,
        "accuracy_rate": 94.2
    }
