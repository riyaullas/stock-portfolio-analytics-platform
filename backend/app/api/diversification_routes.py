print("DIVERSIFICATION ROUTE LOADED")
from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.analytics.diversification_service import (
    calculate_diversification
)

from app.schemas.diversification_schema import (
    DiversificationResponse
)

router = APIRouter(
    prefix="/analytics",
    tags=["Diversification"]
)


@router.get(
    "/diversification/{portfolio_id}",
    response_model=DiversificationResponse
)
def get_diversification(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    return calculate_diversification(
        db,
        portfolio_id
    )