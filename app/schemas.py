from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import date
from enum import Enum

class TransactionType(str, Enum):
    income = "income"
    expense = "expense"

class UserRole(str, Enum):
    viewer = "viewer"
    analyst = "analyst"
    admin = "admin"

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0, description="Amount must be positive")
    type: TransactionType
    category: str
    date: date
    notes: Optional[str] = None

    @validator('amount')
    def amount_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Amount must be positive')
        return v

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int

    class Config:
        from_attributes = True

class TransactionFilter(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    category: Optional[str] = None
    type: Optional[TransactionType] = None

class UserBase(BaseModel):
    username: str
    role: UserRole

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int

    class Config:
        from_attributes = True

class SummaryResponse(BaseModel):
    total_income: float
    total_expenses: float
    current_balance: float
    category_breakdown: dict
    monthly_totals: dict
    recent_transactions: List[Transaction]