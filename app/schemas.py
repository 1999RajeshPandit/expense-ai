
from pydantic import BaseModel, Field


class TransactionSummary(BaseModel):
    total_credit: float = Field(description="Total credited amount")
    total_debit: float = Field(description="Total debited amount")
    spent: float = Field(description="Total spent using UPI")

    largest_credit: float|None
    largest_debit: float|None

    transaction_count: int|None
    net_balance: float|None