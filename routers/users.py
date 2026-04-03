from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import UserCreate, UserOut
from typing import List

router = APIRouter()


def check_role(required_roles: list, x_user_role: str):
    if x_user_role not in required_roles:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied. Required roles: {required_roles}"
        )


@router.post("/", response_model=UserOut)
def create_user(
    data: UserCreate,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)

    existing = db.query(User).filter(User.username == data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    user = User(
        username=data.username,
        email=data.email,
        role=data.role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("/", response_model=List[UserOut])
def get_all_users(
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)
    return db.query(User).all()


@router.get("/{user_id}", response_model=UserOut)
def get_user(
    user_id: int,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": f"User {user_id} deleted successfully"}