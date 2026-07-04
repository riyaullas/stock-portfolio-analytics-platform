from pydantic import BaseModel

class PortfolioValuation(BaseModel):
    invested_value: float
    current_value: float
    profit_loss: float
    profit_loss_percentage: float