from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional     
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    VENDOR = "vendor"

class UserBase(BaseModel):
    full_name: str
    email: EmailStr
    role: UserRole=UserRole.USER

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"