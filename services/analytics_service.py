from sqlalchemy.orm import Session
from sqlalchemy import extract, func
from models import Transaction


def get_summary(db: Session):
    transactions = db.query(Transaction).all()

    total_income = sum(t.amount for t in transactions if t.type == "income")
    total_expenses = sum(t.amount for t in transactions if t.type == "expense")
    balance = total_income - total_expenses

    return {
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "balance": round(balance, 2),
        "total_transactions": len(transactions)
    }


def get_category_breakdown(db: Session):
    transactions = db.query(Transaction).all()

    breakdown = {}
    for t in transactions:
        if t.category not in breakdown:
            breakdown[t.category] = {"income": 0.0, "expense": 0.0}
        breakdown[t.category][t.type] += t.amount

    result = []
    for category, values in breakdown.items():
        result.append({
            "category": category,
            "total_income": round(values["income"], 2),
            "total_expenses": round(values["expense"], 2),
            "net": round(values["income"] - values["expense"], 2)
        })

    return sorted(result, key=lambda x: x["total_expenses"], reverse=True)


def get_monthly_totals(db: Session):
    transactions = db.query(Transaction).all()

    monthly = {}
    for t in transactions:
        key = f"{t.date.year}-{str(t.date.month).zfill(2)}"
        if key not in monthly:
            monthly[key] = {"income": 0.0, "expense": 0.0}
        monthly[key][t.type] += t.amount

    result = []
    for month, values in sorted(monthly.items()):
        result.append({
            "month": month,
            "total_income": round(values["income"], 2),
            "total_expenses": round(values["expense"], 2),
            "net": round(values["income"] - values["expense"], 2)
        })

    return result


def get_recent_transactions(db: Session, limit: int = 5):
    transactions = (
        db.query(Transaction)
        .order_by(Transaction.date.desc())
        .limit(limit)
        .all()
    )

    return [
        {
            "id": t.id,
            "amount": t.amount,
            "type": t.type,
            "category": t.category,
            "date": str(t.date),
            "notes": t.notes
        }
        for t in transactions
    ]