from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, dependencies
from passlib.hash import bcrypt

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=schemas.UserRead)
def create_user(user: schemas.UserCreate, db: Session = Depends(lambda: database.SessionLocal()), admin=Depends(dependencies.require_role("admin"))):
    db_user = models.User(username=user.username, password_hash=bcrypt.hash(
        user.password), role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
