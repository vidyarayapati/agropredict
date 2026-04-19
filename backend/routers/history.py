from fastapi import APIRouter, Depends
from services.history_service import get_user_stats
from middleware.auth_middleware import get_current_user

router = APIRouter(prefix="/api/history", tags=["history"])


@router.get("/stats")
async def stats(current_user=Depends(get_current_user)):
    return await get_user_stats(str(current_user["_id"]))
