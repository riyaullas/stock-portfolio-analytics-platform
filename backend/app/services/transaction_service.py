from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.schemas.transaction_schema import TransactionCreate


def create_transaction(
    db: Session,
    transaction: TransactionCreate
):
    db_transaction = Transaction(
        portfolio_id=transaction.portfolio_id,
        symbol=transaction.symbol,
        transaction_type=transaction.transaction_type,
        quantity=transaction.quantity,
        price=transaction.price,
        transaction_date=transaction.transaction_date
    )

    db.add(db_transaction)

    db.commit()

    db.refresh(db_transaction)

    return db_transaction


def get_transactions(
    db: Session
):
    return db.query(Transaction).all()