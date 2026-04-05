from fastapi import FastAPI
from .database import engine
from . import models
from .routes import transactions, summary, users

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracking System", description="A simple finance tracking API")

app.include_router(transactions.router, prefix="/api", tags=["transactions"])
app.include_router(summary.router, prefix="/api", tags=["summary"])
app.include_router(users.router, prefix="/api", tags=["users"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Finance Tracking System"}