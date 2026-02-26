from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.modules.auth.schemas import RegisterRequest, LoginRequest, UserResponse, TokenResponse
from app.modules.auth.service import register_user, login_user


router = APIRouter(prefix = "/auth", tags = ["Auth"])

@router.post("/register", response_model = TokenResponse)
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    return register_user(db = db, data= request)

@router.post("/login", response_model = TokenResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    return login_user(db = db, data= request)