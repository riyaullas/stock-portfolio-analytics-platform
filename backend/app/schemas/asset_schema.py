from pydantic import BaseModel


class AssetCreate(BaseModel):
    portfolio_id: int
    symbol: str
    quantity: float
    average_buy_price: float


class AssetResponse(BaseModel):
    id: int
    portfolio_id: int
    symbol: str
    quantity: float
    average_buy_price: float

    class Config:
        from_attributes = True