from sqlalchemy.orm import Session

from app.models.asset import Asset


def get_portfolio_summary(
    db: Session,
    portfolio_id: int
):
    assets = (
        db.query(Asset)
        .filter(
            Asset.portfolio_id == portfolio_id
        )
        .all()
    )

    total_assets = len(assets)

    total_quantity = sum(
        asset.quantity
        for asset in assets
    )

    total_invested_value = sum(
        asset.quantity *
        asset.average_buy_price
        for asset in assets
    )

    return {
        "portfolio_id": portfolio_id,
        "total_assets": total_assets,
        "total_quantity": total_quantity,
        "total_invested_value": total_invested_value
    }