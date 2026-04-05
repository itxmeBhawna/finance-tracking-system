# Finance Tracking System

A simple backend API for tracking personal finances built with FastAPI.

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLite**: Lightweight database
- **SQLAlchemy**: ORM for database operations
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server

## Features

- Financial records management (CRUD operations)
- Filtering by date, category, and type
- Summary analytics (income, expenses, balance, etc.)
- Basic role-based access control (viewer, analyst, admin)
- Input validation and error handling

## Setup Instructions

1. Clone or download the project
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   uvicorn app.main:app --reload
   ```
4. The API will be available at `http://127.0.0.1:8000`
5. Interactive API docs at `http://127.0.0.1:8000/docs`

## API Endpoints

### Transactions
- `GET /api/transactions/` - List transactions (with optional filters)
- `GET /api/transactions/{id}` - Get specific transaction
- `POST /api/transactions/` - Create new transaction
- `PUT /api/transactions/{id}` - Update transaction
- `DELETE /api/transactions/{id}` - Delete transaction

### Summary
- `GET /api/summary/` - Get financial summary and analytics

### Users
- `GET /api/users/` - List users (admin only)
- `POST /api/users/` - Create new user (admin only)

All endpoints require a `role` query parameter: `viewer`, `analyst`, or `admin`

## Folder Structure

```
finance-system/
├── requirements.txt
├── README.md
└── app/
    ├── main.py          # FastAPI app and route includes
    ├── database.py      # Database configuration
    ├── models.py        # SQLAlchemy models
    ├── schemas.py       # Pydantic schemas
    ├── crud.py          # Database operations
    └── routes/
        ├── transactions.py  # Transaction endpoints
        ├── summary.py       # Analytics endpoints
        └── users.py         # User management endpoints
```

## Database

The application uses SQLite with a file named `finance.db` in the project root.