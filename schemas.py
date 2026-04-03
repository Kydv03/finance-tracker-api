from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import date


# ─── User Schemas ───────────────────────────────────────

class UserCreate(BaseModel):
    username: str
    email: str
    role: Literal["viewer", "analyst", "admin"] = "viewer"

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    role: str

    class Config:
        from_attributes = True


# ─── Transaction Schemas ─────────────────────────────────

class TransactionCreate(BaseModel):
    amount: float = Field(gt=0, description="Must be greater than 0")
    type: Literal["income", "expense"]
    category: str = Field(min_length=1, max_length=50)
    date: date
    notes: Optional[str] = None
    user_id: int

class TransactionUpdate(BaseModel):
    amount: Optional[float] = Field(default=None, gt=0)
    type: Optional[Literal["income", "expense"]] = None
    category: Optional[str] = None
    date: Optional[date] = None
    notes: Optional[str] = None

class TransactionOut(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    notes: Optional[str]
    user_id: int

    class Config:
        from_attributes = True