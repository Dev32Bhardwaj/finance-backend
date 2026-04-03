from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from sqlalchemy import and_
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, database, dependencies

router = APIRouter(prefix="/records", tags=["records"])


@router.post("/", response_model=schemas.FinancialRecordRead)
def create_record(record: schemas.FinancialRecordCreate, db: Session = Depends(lambda: database.SessionLocal()), admin=Depends(dependencies.require_role("admin"))):
    db_record = models.FinancialRecord(**record.dict(), created_by=admin.id)
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


router = APIRouter(prefix="/records", tags=["records"])

# Create record


@router.post("/", response_model=schemas.FinancialRecordRead)
def create_record(record: schemas.FinancialRecordCreate, db: Session = Depends(lambda: database.SessionLocal()), admin=Depends(dependencies.require_role("admin"))):
    db_record = models.FinancialRecord(**record.dict(), created_by=admin.id)
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

# List records with optional filters


@router.get("/", response_model=List[schemas.FinancialRecordRead])
def list_records(
    type: Optional[schemas.RecordTypeEnum] = None,
    category: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(lambda: database.SessionLocal()),
    user=Depends(dependencies.require_role("viewer", "analyst", "admin"))
):
    query = db.query(models.FinancialRecord)
    if type:
        query = query.filter(models.FinancialRecord.type == type)
    if category:
        query = query.filter(models.FinancialRecord.category == category)
    if start_date:
        query = query.filter(models.FinancialRecord.date >= start_date)
    if end_date:
        query = query.filter(models.FinancialRecord.date <= end_date)
    return query.all()

# Get single record


@router.get("/{record_id}", response_model=schemas.FinancialRecordRead)
def get_record(record_id: int, db: Session = Depends(lambda: database.SessionLocal()), user=Depends(dependencies.require_role("viewer", "analyst", "admin"))):
    record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

# Update record


@router.patch("/{record_id}", response_model=schemas.FinancialRecordRead)
def update_record(record_id: int, record: schemas.FinancialRecordCreate, db: Session = Depends(lambda: database.SessionLocal()), admin=Depends(dependencies.require_role("admin"))):
    db_record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
    for key, value in record.dict().items():
        setattr(db_record, key, value)
    db.commit()
    db.refresh(db_record)
    return db_record

# Delete record


@router.delete("/{record_id}")
def delete_record(record_id: int, db: Session = Depends(lambda: database.SessionLocal()), admin=Depends(dependencies.require_role("admin"))):
    db_record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")
    db.delete(db_record)
    db.commit()
    return {"detail": "Record deleted"}


@router.get("/", response_model=List[schemas.FinancialRecordRead])
def list_records(
        limit: int = 10,
        offset: int = 0,
        db: Session = Depends(lambda: database.SessionLocal()),
        user=Depends(dependencies.require_role("viewer", "analyst", "admin"))):

    return db.query(models.FinancialRecord).offset(offset).limit(limit).all()
