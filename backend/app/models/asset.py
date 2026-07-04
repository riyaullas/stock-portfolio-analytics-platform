from sqlalchemy import Column
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from app.db.base import Base


class Asset(Base):
    __tablename__ = "assets"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    portfolio_id = Column(
        Integer,
        ForeignKey("portfolios.id")
    )

    symbol = Column(
        String,
        nullable=False
    )

    quantity = Column(
        Float,
        nullable=False
    )

    average_buy_price = Column(
        Float,
        nullable=False
    )