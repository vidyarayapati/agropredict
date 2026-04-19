from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException

from database import get_db
from middleware.auth_middleware import get_current_user
from models.user import UserCreate, UserLogin, TokenResponse
from services.auth_service import (
    create_token,
    hash_password,
    user_to_out,
    verify_password,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/signup", response_model=TokenResponse)
async def signup(data: UserCreate):
    db = get_db()
    existing = await db.users.find_one({"email": data.email})
    if existing:
        raise HTTPException(400, "Email already registered")
    user_doc = {
        "name": data.name,
        "email": data.email,
        "password_hash": hash_password(data.password),
        "state": data.state,
        "farm_size": data.farm_size,
        "role": "farmer",
        "created_at": datetime.utcnow()
    }
    result = await db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    token = create_token(str(result.inserted_id))
    return TokenResponse(
        access_token=token, user=user_to_out(user_doc))


@router.post("/login", response_model=TokenResponse)
async def login(data: UserLogin):
    db = get_db()
    user = await db.users.find_one({"email": data.email})
    if not user or not verify_password(
            data.password, user["password_hash"]):
        raise HTTPException(401, "Invalid email or password")
    token = create_token(str(user["_id"]))
    return TokenResponse(
        access_token=token, user=user_to_out(user))


@router.get("/me")
async def get_me(current_user=Depends(get_current_user)):
    return user_to_out(current_user)
