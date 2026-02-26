from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.modules.auth.models import User
from app.core.security import hash_password, verify_password, create_access_token, decode_access_token
from app.modules.auth.schemas import RegisterRequest, LoginRequest
from datetime import datetime

def register_user(db: Session, data: RegisterRequest) -> dict:
    """User registration: check user -> save user -> give access token"""

    existing_user = db.query(User).filter(User.username == data.username).first()

    if existing_user:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "User already exists"
        )
    
    hashed_password = hash_password(str(data.password))

    new_user = User(
        name = data.name,
        username = data.username,
        phone_number = data.phone_number,
        hashed_password = hashed_password
        )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    token = create_access_token({"user_id": new_user.id})

    return {"access_token": token, "token_type": "bearer"}


def login_user(db: Session, data: LoginRequest) -> dict:
    """check user -> match password with hashed -> give token"""

    existing_user = db.query(User).filter(User.username == data.username).first()

    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    if not verify_password(data.password, existing_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    token = create_access_token({"user_id": existing_user.id})

    return {"access_token": token, "token_type": "bearer"}

