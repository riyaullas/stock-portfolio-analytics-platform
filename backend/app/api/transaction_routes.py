from typing import List

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.transaction_schema import (
    TransactionCreate,
    TransactionResponse
)
from app.services.transaction_service import (
    create_transaction,
    get_transactions
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post(
    "",
    response_model=TransactionResponse
)
def add_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):
    return create_transaction(
        db,
        transaction
    )


@router.get(
    "",
    response_model=List[TransactionResponse]
)
def fetch_transactions(
    db: Session = Depends(get_db)
):
    return get_transactions(db)