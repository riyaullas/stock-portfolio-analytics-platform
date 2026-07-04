from collections import defaultdict

from sqlalchemy.orm import Session

from app.models.transaction import Transaction


def get_holdings(
    db: Session,
    portfolio_id: int
):
    transactions = (
        db.query(Transaction)
        .filter(
            Transaction.portfolio_id == portfolio_id
        )
        .all()
    )

    holdings = defaultdict(float)

    for transaction in transactions:

        if transaction.transaction_type.upper() == "BUY":
            holdings[
                transaction.symbol
            ] += transaction.quantity

        elif transaction.transaction_type.upper() == "SELL":
            holdings[
                transaction.symbol
            ] -= transaction.quantity

    return [
        {
            "symbol": symbol,
            "quantity": quantity
        }
        for symbol, quantity
        in holdings.items()
        if quantity > 0
    ]