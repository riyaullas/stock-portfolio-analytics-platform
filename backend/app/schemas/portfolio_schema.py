from pydantic import BaseModel


class PortfolioCreate(BaseModel):
    portfolio_name: str
    owner_name: str


class PortfolioResponse(BaseModel):
    id: int
    portfolio_name: str
    owner_name: str

    class Config:
        from_attributes = True