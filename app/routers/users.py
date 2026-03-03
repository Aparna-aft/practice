from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.dependencies.auth import role_required
from app.models.user import User, UserRole
from app.schemas.users import UserResponse, UserBase
from app.crud.users import (
    get_user,
    get_all_users,
    update_user,
    delete_user
)

router = APIRouter()


# 🔹 Get All Users
@router.get("/", response_model=List[UserResponse])
def read_users(db: Session = Depends(get_db)):
    return get_all_users(db)


# 🔹 Get Single User
@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# 🔹 Update User
@router.put("/{user_id}", response_model=UserResponse)
def update_user_details(
    user_id: int,
    user_data: UserBase,
    db: Session = Depends(get_db)
):
    updated_user = update_user(
        db=db,
        user_id=user_id,
        full_name=user_data.full_name,
        email=user_data.email,
        role=user_data.role
    )

    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")

    return updated_user


# 🔹 Delete User
@router.delete("/{user_id}")
def remove_user(user_id: int, db: Session = Depends(get_db)):
    deleted = delete_user(db, user_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User deleted successfully"}

@router.get("/user/profile")
def user_profile(
    current_user: User = Depends(role_required(UserRole.USER))
):
    return {"message": "User Access"}