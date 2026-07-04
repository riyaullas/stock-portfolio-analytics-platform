from datetime import date

from pydantic import BaseModel


class TransactionCreate(BaseModel):
    portfolio_id: int
    symbol: str
    transaction_type: str
    quantity: float
    price: float
    transaction_date: date


class TransactionResponse(BaseModel):
    id: int
    portfolio_id: int
    symbol: str
    transaction_type: str
    quantity: float
    price: float
    transaction_date: date

    class Config:
        from_attributes = True