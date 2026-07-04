from typing import List

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.holdings_schema import HoldingResponse
from app.services.holdings_service import get_holdings

router = APIRouter(
    prefix="/analytics",
    tags=["Holdings"]
)


@router.get(
    "/holdings/{portfolio_id}",
    response_model=List[HoldingResponse]
)
def fetch_holdings(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    return get_holdings(
        db,
        portfolio_id
    )