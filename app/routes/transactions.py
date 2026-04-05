from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from .. import crud, models, schemas
from ..database import get_db

router = APIRouter()

def check_permissions(role: str, required: str):
    roles = ["viewer", "analyst", "admin"]
    if roles.index(role) < roles.index(required):
        raise HTTPException(status_code=403, detail="Insufficient permissions")

@router.get("/transactions/", response_model=List[schemas.Transaction])
def read_transactions(
    skip: int = 0,
    limit: int = 100,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    category: Optional[str] = None,
    type: Optional[schemas.TransactionType] = None,
    role: str = Query(..., description="User role: viewer, analyst, admin"),
    db: Session = Depends(get_db)
):
    check_permissions(role, "viewer")
    filters = schemas.TransactionFilter(
        start_date=start_date,
        end_date=end_date,
        category=category,
        type=type
    )
    transactions = crud.get_transactions(db, skip=skip, limit=limit, filters=filters)
    return transactions

@router.get("/transactions/{transaction_id}", response_model=schemas.Transaction)
def read_transaction(transaction_id: int, role: str = Query(...), db: Session = Depends(get_db)):
    check_permissions(role, "viewer")
    db_transaction = crud.get_transaction(db, transaction_id=transaction_id)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return db_transaction

@router.post("/transactions/", response_model=schemas.Transaction)
def create_transaction(transaction: schemas.TransactionCreate, role: str = Query(...), db: Session = Depends(get_db)):
    check_permissions(role, "admin")
    return crud.create_transaction(db=db, transaction=transaction)

@router.put("/transactions/{transaction_id}", response_model=schemas.Transaction)
def update_transaction(transaction_id: int, transaction: schemas.TransactionCreate, role: str = Query(...), db: Session = Depends(get_db)):
    check_permissions(role, "admin")
    db_transaction = crud.update_transaction(db, transaction_id=transaction_id, transaction=transaction)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return db_transaction

@router.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, role: str = Query(...), db: Session = Depends(get_db)):
    check_permissions(role, "admin")
    db_transaction = crud.delete_transaction(db, transaction_id=transaction_id)
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Transaction deleted"}