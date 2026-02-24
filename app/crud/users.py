from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User

def create_user(db:Session,full_name:str,email:str,hashed_password:str,role:str="user")->User:
    user = User(full_name=full_name,email=email,hashed_password=hashed_password,role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user(db:Session,user_id:int)->User|None:
    stmt = select(User).where(User.id==user_id)
    result = db.execute(stmt)
    return result.scalar_one_or_none()

def get_all_users(db:Session)->list[User]:
    stmt = select(User)
    result = db.execute(stmt)
    return result.scalars().all()

def update_user(db:Session,user_id:int,full_name:str|None=None,email:str|None=None,role:str|None=None)->User|None:
    stmt = select(User).where(User.id==user_id)
    result = db.execute(stmt)
    user = result.scalar_one_or_none()
    if user:
        if full_name:
            user.full_name = full_name
        if email:
            user.email = email
        if role:
            user.role = role
        db.commit()
        db.refresh(user)
        return user
    return None

def delete_user(db:Session,user_id:int)->bool:
    stmt = select(User).where(User.id==user_id)
    result = db.execute(stmt)
    user = result.scalar_one_or_none()
    if user:
        db.delete(user)
        db.commit()
        return True
    return False

def get_user_by_email(db:Session,email:str)->User|None:
    stmt = select(User).where(User.email==email)
    result = db.execute(stmt)
    return result.scalar_one_or_none()