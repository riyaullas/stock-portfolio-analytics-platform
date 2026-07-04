from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.analytics.valuation_service import (
    calculate_portfolio_value
)
from app.schemas.valuation_schema import (
    PortfolioValuation
)

router = APIRouter(
    prefix="/analytics",
    tags=["Valuation"]
)


@router.get(
    "/valuation/{portfolio_id}",
    response_model=PortfolioValuation
)
def get_portfolio_valuation(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    return calculate_portfolio_value(
        db,
        portfolio_id
    )