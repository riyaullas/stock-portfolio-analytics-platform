from sqlalchemy.orm import Session

from app.models.portfolio import Portfolio
from app.schemas.portfolio_schema import PortfolioCreate


def create_portfolio(
    db: Session,
    portfolio: PortfolioCreate
):
    new_portfolio = Portfolio(
        portfolio_name=portfolio.portfolio_name,
        owner_name=portfolio.owner_name
    )

    db.add(new_portfolio)

    db.commit()

    db.refresh(new_portfolio)

    return new_portfolio


def get_all_portfolios(
    db: Session
):
    return db.query(Portfolio).all()