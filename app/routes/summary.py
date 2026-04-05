from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import get_db

router = APIRouter()

@router.get("/summary/", response_model=schemas.SummaryResponse)
def get_summary(role: str = Query(..., description="User role"), db: Session = Depends(get_db)):
    # Assuming viewer can see summary
    total_income = crud.get_total_income(db)
    total_expenses = crud.get_total_expenses(db)
    current_balance = total_income - total_expenses
    category_breakdown = crud.get_category_breakdown(db)
    monthly_totals = crud.get_monthly_totals(db)
    recent_transactions = crud.get_recent_transactions(db)
    return schemas.SummaryResponse(
        total_income=total_income,
        total_expenses=total_expenses,
        current_balance=current_balance,
        category_breakdown=category_breakdown,
        monthly_totals=monthly_totals,
        recent_transactions=recent_transactions
    )