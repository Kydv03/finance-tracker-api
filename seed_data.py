from database import SessionLocal, engine, Base
from models import User, Transaction
from datetime import date

# Create all tables
Base.metadata.create_all(bind=engine)

def seed():
    db = SessionLocal()

    # Clear existing data
    db.query(Transaction).delete()
    db.query(User).delete()
    db.commit()

    # ─── Create Users ───────────────────────────────────────
    admin = User(username="admin_user", email="admin@finance.com", role="admin")
    analyst = User(username="analyst_user", email="analyst@finance.com", role="analyst")
    viewer = User(username="viewer_user", email="viewer@finance.com", role="viewer")

    db.add_all([admin, analyst, viewer])
    db.commit()
    db.refresh(admin)

    # ─── Create Transactions ────────────────────────────────
    transactions = [
        Transaction(amount=75000, type="income", category="salary",
                    date=date(2024, 1, 1), notes="January salary", user_id=admin.id),
        Transaction(amount=75000, type="income", category="salary",
                    date=date(2024, 2, 1), notes="February salary", user_id=admin.id),
        Transaction(amount=75000, type="income", category="salary",
                    date=date(2024, 3, 1), notes="March salary", user_id=admin.id),
        Transaction(amount=5000, type="income", category="freelance",
                    date=date(2024, 1, 15), notes="Website project", user_id=admin.id),
        Transaction(amount=8000, type="income", category="freelance",
                    date=date(2024, 2, 20), notes="Logo design project", user_id=admin.id),
        Transaction(amount=12000, type="expense", category="rent",
                    date=date(2024, 1, 5), notes="January rent", user_id=admin.id),
        Transaction(amount=12000, type="expense", category="rent",
                    date=date(2024, 2, 5), notes="February rent", user_id=admin.id),
        Transaction(amount=12000, type="expense", category="rent",
                    date=date(2024, 3, 5), notes="March rent", user_id=admin.id),
        Transaction(amount=4500, type="expense", category="food",
                    date=date(2024, 1, 10), notes="Groceries and dining", user_id=admin.id),
        Transaction(amount=3800, type="expense", category="food",
                    date=date(2024, 2, 12), notes="Groceries and dining", user_id=admin.id),
        Transaction(amount=4200, type="expense", category="food",
                    date=date(2024, 3, 8), notes="Groceries and dining", user_id=admin.id),
        Transaction(amount=1500, type="expense", category="transport",
                    date=date(2024, 1, 20), notes="Fuel and cab", user_id=admin.id),
        Transaction(amount=1200, type="expense", category="transport",
                    date=date(2024, 2, 18), notes="Fuel and cab", user_id=admin.id),
        Transaction(amount=999, type="expense", category="subscriptions",
                    date=date(2024, 1, 1), notes="Netflix, Spotify", user_id=admin.id),
        Transaction(amount=999, type="expense", category="subscriptions",
                    date=date(2024, 2, 1), notes="Netflix, Spotify", user_id=admin.id),
        Transaction(amount=999, type="expense", category="subscriptions",
                    date=date(2024, 3, 1), notes="Netflix, Spotify", user_id=admin.id),
        Transaction(amount=2500, type="expense", category="shopping",
                    date=date(2024, 1, 25), notes="Clothes and accessories", user_id=admin.id),
        Transaction(amount=15000, type="income", category="bonus",
                    date=date(2024, 3, 31), notes="Q1 performance bonus", user_id=admin.id),
        Transaction(amount=3000, type="expense", category="health",
                    date=date(2024, 2, 14), notes="Doctor and medicines", user_id=admin.id),
        Transaction(amount=6000, type="expense", category="education",
                    date=date(2024, 3, 20), notes="Online courses", user_id=admin.id),
    ]

    db.add_all(transactions)
    db.commit()
    db.close()

    print("✅ Seed data created successfully!")
    print("👤 Users created: admin_user, analyst_user, viewer_user")
    print("💰 Transactions created: 20 records across Jan-Mar 2024")
    print("")
    print("🔑 Use these roles in the x-user-role header:")
    print("   admin   → full access")
    print("   analyst → view + analytics")
    print("   viewer  → view only")

if __name__ == "__main__":
    seed()