from pydantic import BaseModel


class PortfolioSummaryResponse(BaseModel):
    portfolio_id: int
    total_assets: int
    total_quantity: float
    total_invested_value: float