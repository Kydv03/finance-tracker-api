from fastapi import APIRouter, Depends, Header, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from services import analytics_service

router = APIRouter()


def check_role(required_roles: list, x_user_role: str):
    if x_user_role not in required_roles:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied. Required roles: {required_roles}"
        )


@router.get("/summary")
def get_summary(
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["viewer", "analyst", "admin"], x_user_role)
    return analytics_service.get_summary(db)


@router.get("/by-category")
def get_category_breakdown(
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["analyst", "admin"], x_user_role)
    return analytics_service.get_category_breakdown(db)


@router.get("/monthly")
def get_monthly_totals(
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["analyst", "admin"], x_user_role)
    return analytics_service.get_monthly_totals(db)


@router.get("/recent")
def get_recent_transactions(
    limit: int = Query(default=5, ge=1, le=50),
    x_user_role: str = Header(default="viewer"),
    db: Session = Depends(get_db)
):
    check_role(["viewer", "analyst", "admin"], x_user_role)
    return analytics_service.get_recent_transactions(db, limit)