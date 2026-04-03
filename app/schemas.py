from pydantic import BaseModel
from datetime import date
from typing import Optional
from enum import Enum


class RoleEnum(str, Enum):
    viewer = "viewer"
    analyst = "analyst"
    admin = "admin"


class RecordTypeEnum(str, Enum):
    income = "income"
    expense = "expense"


class UserCreate(BaseModel):
    username: str
    password: str
    role: RoleEnum


class UserRead(BaseModel):
    id: int
    username: str
    role: RoleEnum
    status: bool

    class Config:
        orm_mode = True


class FinancialRecordCreate(BaseModel):
    amount: float
    type: RecordTypeEnum
    category: str
    description: Optional[str]
    date: date


class FinancialRecordRead(FinancialRecordCreate):
    id: int
    created_by: int

    class Config:
        orm_mode = True
