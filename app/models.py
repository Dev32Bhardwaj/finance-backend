from sqlalchemy import Column, Integer, String, Boolean, Date, DECIMAL, ForeignKey, Enum
from sqlalchemy.orm import relationship
from .database import Base
import enum


class RoleEnum(str, enum.Enum):
    viewer = "viewer"
    analyst = "analyst"
    admin = "admin"


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(Enum(RoleEnum), default=RoleEnum.viewer)
    status = Column(Boolean, default=True)
    records = relationship("FinancialRecord", back_populates="creator")


class RecordTypeEnum(str, enum.Enum):
    income = "income"
    expense = "expense"


class FinancialRecord(Base):
    __tablename__ = "records"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(DECIMAL(12, 2))
    type = Column(Enum(RecordTypeEnum))
    category = Column(String)
    description = Column(String, nullable=True)
    date = Column(Date)
    created_by = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User", back_populates="records")
