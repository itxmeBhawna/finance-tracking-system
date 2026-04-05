from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from .. import crud, models, schemas
from ..database import get_db

router = APIRouter()

@router.get("/users/", response_model=List[schemas.User])
def read_users(skip: int = 0, limit: int = 100, role: str = Query(...), db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can view users")
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@router.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, role: str = Query(...), db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can create users")
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    return crud.create_user(db=db, user=user)