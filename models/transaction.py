
from pydantic import BaseModel, Field
from enum import Enum


class TransactionType(str, Enum):
    CREDIT = "credit"
    DEBIT = "debit"


class TransactionCreate(BaseModel):
    account_id: int
    amount: float = Field(
        ...,
        gt=0,
        description="Montant de la transaction"
    )
    transaction_type: TransactionType
