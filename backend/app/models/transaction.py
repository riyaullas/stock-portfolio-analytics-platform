from sqlalchemy import Column
from sqlalchemy import Date
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from app.db.base import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    portfolio_id = Column(
        Integer,
        ForeignKey("portfolios.id")
    )

    symbol = Column(String, nullable=False)

    transaction_type = Column(
        String,
        nullable=False
    )

    quantity = Column(Float, nullable=False)

    price = Column(Float, nullable=False)

    transaction_date = Column(
        Date,
        nullable=False
    )