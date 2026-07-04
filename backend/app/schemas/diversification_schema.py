from pydantic import BaseModel


class DiversificationResponse(BaseModel):
    total_assets: int
    largest_position: str
    largest_position_percentage: float
    diversification_score: float
    risk_level: str