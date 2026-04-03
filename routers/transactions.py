from fastapi import APIRouter, Depends, Query, Header, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import TransactionCreate, TransactionUpdate, TransactionOut
from services import transaction_service
from typing import List, Optional

router = APIRouter()


def check_role(required_roles: list, x_user_role: str):
    if x_user_role not in required_roles:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied. Required role: {required_roles}"
        )


@router.get("/", response_model=List[TransactionOut])
def get_transactions(
    type: Optional[str] = Query(None, description="Filter by income or expense"),
    category: Optional[str] = Query(None, description="Filter by category"),
    month: Optional[int] = Query(None, description="Filter by month number 1-12"),
    year: Optional[int] = Query(None, description="Filter by year"),
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["viewer", "analyst", "admin"], x_user_role)
    return transaction_service.get_all_transactions(db, type, category, month, year)


@router.post("/", response_model=TransactionOut)
def create_transaction(
    data: TransactionCreate,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)
    return transaction_service.create_transaction(db, data)


@router.get("/{transaction_id}", response_model=TransactionOut)
def get_transaction(
    transaction_id: int,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["viewer", "analyst", "admin"], x_user_role)
    return transaction_service.get_transaction_by_id(db, transaction_id)


@router.put("/{transaction_id}", response_model=TransactionOut)
def update_transaction(
    transaction_id: int,
    data: TransactionUpdate,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)
    return transaction_service.update_transaction(db, transaction_id, data)


@router.delete("/{transaction_id}")
def delete_transaction(
    transaction_id: int,
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["admin"], x_user_role)
    return transaction_service.delete_transaction(db, transaction_id)