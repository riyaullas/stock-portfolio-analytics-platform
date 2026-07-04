from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.analytics_schema import (
    PortfolioSummaryResponse
)
from app.services.analytics_service import (
    get_portfolio_summary
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get(
    "/portfolio-summary/{portfolio_id}",
    response_model=PortfolioSummaryResponse
)
def portfolio_summary(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    return get_portfolio_summary(
        db,
        portfolio_id
    )