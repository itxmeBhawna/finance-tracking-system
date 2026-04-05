from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional
from datetime import date

def get_transactions(db: Session, skip: int = 0, limit: int = 100, filters: Optional[schemas.TransactionFilter] = None):
    query = db.query(models.Transaction)
    if filters:
        if filters.start_date:
            query = query.filter(models.Transaction.date >= filters.start_date)
        if filters.end_date:
            query = query.filter(models.Transaction.date <= filters.end_date)
        if filters.category:
            query = query.filter(models.Transaction.category == filters.category)
        if filters.type:
            query = query.filter(models.Transaction.type == filters.type.value)
    return query.offset(skip).limit(limit).all()

def get_transaction(db: Session, transaction_id: int):
    return db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()

def create_transaction(db: Session, transaction: schemas.TransactionCreate):
    db_transaction = models.Transaction(**transaction.dict())
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

def update_transaction(db: Session, transaction_id: int, transaction: schemas.TransactionCreate):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if db_transaction:
        for key, value in transaction.dict().items():
            setattr(db_transaction, key, value)
        db.commit()
        db.refresh(db_transaction)
    return db_transaction

def delete_transaction(db: Session, transaction_id: int):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if db_transaction:
        db.delete(db_transaction)
        db.commit()
    return db_transaction

# User CRUD
def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Analytics functions
def get_total_income(db: Session):
    result = db.query(models.Transaction).filter(models.Transaction.type == "income").all()
    return sum(t.amount for t in result)

def get_total_expenses(db: Session):
    result = db.query(models.Transaction).filter(models.Transaction.type == "expense").all()
    return sum(t.amount for t in result)

def get_category_breakdown(db: Session):
    # Group by category and sum amounts
    from sqlalchemy import func
    results = db.query(models.Transaction.category, func.sum(models.Transaction.amount)).group_by(models.Transaction.category).all()
    return {cat: amt for cat, amt in results}

def get_monthly_totals(db: Session):
    from sqlalchemy import func
    results = db.query(func.strftime('%Y-%m', models.Transaction.date), func.sum(models.Transaction.amount)).group_by(func.strftime('%Y-%m', models.Transaction.date)).all()
    return {period: amt for period, amt in results}

def get_recent_transactions(db: Session, limit: int = 10):
    return db.query(models.Transaction).order_by(models.Transaction.date.desc()).limit(limit).all()