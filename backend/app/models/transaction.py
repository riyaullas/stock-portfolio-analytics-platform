from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from app.db.base import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    portfolio_id = Column(
        Integer,
        ForeignKey("portfolios.id")
    )

    symbol = Column(String, nullable=False)

    transaction_type = Column(String, nullable=False)

    quantity = Column(Float, nullable=False)

    price = Column(Float, nullable=False)

    transaction_date = Column(Date, nullable=False)