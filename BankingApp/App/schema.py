from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional


class TransactionType(str, Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    TRANSFER = "transfer"


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class AccountCreate(BaseModel):
    user_id: int
    account_number: str


class TransactionBase(BaseModel):
    type: TransactionType
    amount: float
    description: Optional[str] = None


class TransactionResponse(TransactionBase):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True


class AccountResponse(BaseModel):
    id: int
    account_number: str
    balance: float

    class Config:
        orm_mode = True


class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True
