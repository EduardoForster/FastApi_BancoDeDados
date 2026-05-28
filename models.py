from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
from typing import Optional

class TransactionType(str, Enum):
    deposit = "deposit"
    withdraw = "withdraw"

class TransactionCreate(BaseModel):
    type: TransactionType
    amount: float = Field(..., gt=0, description="Valor deve ser maior que zero")
    description: Optional[str] = Field(None, max_length=256)

class TransactionResponse(BaseModel):
    id: str
    type: TransactionType
    amount: float
    description: Optional[str]
    timestamp: datetime

class AccountCreate(BaseModel):
    owner_name: str = Field(..., min_length=3, description="Nome do titular da conta")
    password: str = Field(..., min_length=6, description="Senha para autenticação")

class AccountResponse(BaseModel):
    id: str
    owner_name: str
    balance: float
    transactions: list[TransactionResponse]
