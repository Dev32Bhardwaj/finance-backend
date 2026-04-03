# Finance Dashboard Backend

## Overview

This project is a backend system for managing financial records with role-based access control. It demonstrates API design, authentication, data processing, and clean backend architecture using FastAPI.

---

## Features

### User & Role Management

- Create and manage users
- Role-based access control (RBAC)
- Roles:
  - **Viewer**: Read-only access
  - **Analyst**: Access to records and analytics
  - **Admin**: Full access (CRUD + user management)

---

### Financial Records

- Create, read, update, delete records

- Fields:
  - Amount
  - Type (income / expense)
  - Category
  - Date
  - Description

- Supports filtering:
  - By type
  - By category
  - By date range

- Pagination:
  - `limit` and `offset`

---

### Dashboard APIs

- Total income
- Total expenses
- Net balance
- Category-wise totals

---

### Authentication

- JWT-based authentication
- Secure password hashing
- Protected routes using role-based dependencies

---

## Tech Stack

- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- JWT (python-jose)
- Passlib

---

## Setup Instructions

### 1. Clone repo

```bash
git clone https://github.com/Dev32Bhardwaj/finance-backend.git
cd finance-backend
```

### 2. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run server

```bash
uvicorn app.main:app --reload
```

### 5. Open API docs

http://127.0.0.1:8000/docs

---

## Authentication Flow

1. Create admin using `temp.py`
2. Login via `/token`
3. Copy access token
4. Click **Authorize** in Swagger
5. Use: `Bearer <token>`

---

## Example APIs

### Login

POST `/token`

### Create Record (Admin)

POST `/records`

### Get Records

GET `/records?limit=10&offset=0`

### Dashboard Summary

GET `/dashboard/summary`

### Category Totals

GET `/dashboard/category-totals`

---

## Access Control

| Role    | Permissions      |
| ------- | ---------------- |
| Viewer  | Read only        |
| Analyst | Read + analytics |
| Admin   | Full access      |

---

## Design Decisions

- Used FastAPI for fast development and automatic validation
- Implemented RBAC using dependency injection
- Used SQLAlchemy ORM for structured data modeling
- Aggregations handled at database level for efficiency
- Modular architecture for scalability

---

## Assumptions

- Single-user organization
- Basic authentication (no OAuth)
- SQLite for simplicity

---

## Future Improvements

- Monthly trend analytics
- Soft delete support
- Pagination metadata
- Unit tests
- Docker deployment

---

## Author

Dev Bhardwaj
