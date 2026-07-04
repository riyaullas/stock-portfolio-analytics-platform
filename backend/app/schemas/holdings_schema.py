from pydantic import BaseModel


class HoldingResponse(BaseModel):
    symbol: str
    quantity: float