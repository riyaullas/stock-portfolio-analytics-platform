from sqlalchemy.orm import Session

from app.models.asset import Asset
from app.schemas.asset_schema import AssetCreate


def create_asset(db: Session, asset: AssetCreate):
    db_asset = Asset(
        portfolio_id=asset.portfolio_id,
        symbol=asset.symbol,
        quantity=asset.quantity,
        average_buy_price=asset.average_buy_price
    )

    db.add(db_asset)
    db.commit()
    db.refresh(db_asset)

    return db_asset


def get_assets(db: Session):
    return db.query(Asset).all()
