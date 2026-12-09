from fastapi import APIRouter, HTTPException
from app.models.schemas import RegisterRequest, LoginRequest
from app.services.auth_service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def register(data: RegisterRequest):
    try:
        register_user(data.username, data.password, data.city, data.pan)
        return {"message": "Registered successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
def login(data: LoginRequest):
    user = login_user(data.username, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid login")
    return user