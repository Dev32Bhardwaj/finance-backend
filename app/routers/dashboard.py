from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import models, database, dependencies
from sqlalchemy import extract


router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary")
def summary(db: Session = Depends(lambda: database.SessionLocal()), user=Depends(dependencies.require_role("analyst", "admin"))):
    total_income = db.query(func.sum(models.FinancialRecord.amount)).filter(
        models.FinancialRecord.type == "income").scalar() or 0
    total_expense = db.query(func.sum(models.FinancialRecord.amount)).filter(
        models.FinancialRecord.type == "expense").scalar() or 0
    return {
        "total_income": float(total_income),
        "total_expense": float(total_expense),
        "net_balance": float(total_income - total_expense)
    }


@router.get("/monthly-trends")
def monthly_trends(db: Session = Depends(lambda: database.SessionLocal()), user=Depends(dependencies.require_role("analyst", "admin"))):
    results = db.query(
        extract("month", models.FinancialRecord.date).label("month"),
        models.FinancialRecord.type,
        func.sum(models.FinancialRecord.amount).label("total")
    ).group_by("month", models.FinancialRecord.type).all()
    return results


@router.get("/category-totals")
def category_totals(
        db: Session = Depends(lambda: database.SessionLocal()),
        user=Depends(dependencies.require_role("analyst", "admin"))):
    results = db.query(
        models.FinancialRecord.category,
        func.sum(models.FinancialRecord.amount)
    ).group_by(models.FinancialRecord.category).all()

    return [{"category": r[0], "total": float(r[1])} for r in results]
