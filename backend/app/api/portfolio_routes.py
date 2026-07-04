from typing import List

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.portfolio_schema import PortfolioCreate
from app.schemas.portfolio_schema import PortfolioResponse
from app.services.portfolio_service import create_portfolio
from app.services.portfolio_service import get_all_portfolios

router = APIRouter(
    prefix="/portfolios",
    tags=["Portfolios"]
)


@router.post(
    "",
    response_model=PortfolioResponse
)
def create_new_portfolio(
    portfolio: PortfolioCreate,
    db: Session = Depends(get_db)
):
    return create_portfolio(
        db,
        portfolio
    )


@router.get(
    "",
    response_model=List[PortfolioResponse]
)
def fetch_portfolios(
    db: Session = Depends(get_db)
):
    return get_all_portfolios(db)