from pydantic import BaseModel
from datetime import datetime

class RegisterRequest(BaseModel):
    name: str
    username: str
    phone_number: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

class UserResponse(BaseModel):
    id: int
    name: str
    username: str
    phone_number: str
    created_at: datetime
