from fastapi import FastAPI
from database import engine, Base
from routers import transactions, analytics, users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Tracker API",
    description="Manage income, expenses and financial summaries.",
    version="1.0.0"
)

app.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
app.include_router(users.router, prefix="/users", tags=["Users"])

@app.get("/")
def root():
    return {"message": "Finance Tracker API is running! Visit /docs"}