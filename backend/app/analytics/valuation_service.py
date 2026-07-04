from app.services.transaction_service import get_transactions


CURRENT_PRICES = {
    "TCS": 4200,
    "INFY": 1800,
    "RELIANCE": 3000
}


def calculate_portfolio_value(db, portfolio_id: int):
    transactions = get_transactions(db)

    portfolio_transactions = [
        t for t in transactions
        if t.portfolio_id == portfolio_id
    ]

    invested_value = 0
    current_value = 0

    for transaction in portfolio_transactions:

        invested_value += (
            transaction.quantity *
            transaction.price
        )

        current_price = CURRENT_PRICES.get(
            transaction.symbol,
            transaction.price
        )

        current_value += (
            transaction.quantity *
            current_price
        )

    profit_loss = (
        current_value -
        invested_value
    )

    profit_loss_percentage = 0

    if invested_value > 0:
        profit_loss_percentage = (
            profit_loss /
            invested_value
        ) * 100

    return {
        "invested_value": round(invested_value, 2),
        "current_value": round(current_value, 2),
        "profit_loss": round(profit_loss, 2),
        "profit_loss_percentage": round(
            profit_loss_percentage,
            2
        )
    }