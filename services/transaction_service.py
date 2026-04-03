from sqlalchemy.orm import Session
from sqlalchemy import extract
from models import Transaction
from schemas import TransactionCreate, TransactionUpdate
from fastapi import HTTPException
from datetime import date


def create_transaction(db: Session, data: TransactionCreate):
    transaction = Transaction(
        amount=data.amount,
        type=data.type,
        category=data.category,
        date=data.date,
        notes=data.notes,
        user_id=data.user_id
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_all_transactions(
    db: Session,
    type: str = None,
    category: str = None,
    month: int = None,
    year: int = None
):
    query = db.query(Transaction)

    if type:
        query = query.filter(Transaction.type == type)
    if category:
        query = query.filter(Transaction.category == category)
    if month:
        query = query.filter(extract("month", Transaction.date) == month)
    if year:
        query = query.filter(extract("year", Transaction.date) == year)

    return query.order_by(Transaction.date.desc()).all()


def get_transaction_by_id(db: Session, transaction_id: int):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction


def update_transaction(db: Session, transaction_id: int, data: TransactionUpdate):
    transaction = get_transaction_by_id(db, transaction_id)

    if data.amount is not None:
        transaction.amount = data.amount
    if data.type is not None:
        transaction.type = data.type
    if data.category is not None:
        transaction.category = data.category
    if data.date is not None:
        transaction.date = data.date
    if data.notes is not None:
        transaction.notes = data.notes

    db.commit()
    db.refresh(transaction)
    return transaction


def delete_transaction(db: Session, transaction_id: int):
    transaction = get_transaction_by_id(db, transaction_id)
    db.delete(transaction)
    db.commit()
    return {"message": f"Transaction {transaction_id} deleted successfully"}