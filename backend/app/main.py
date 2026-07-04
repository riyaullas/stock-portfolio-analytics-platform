from app.api.valuation_routes import router as valuation_router
from app.api.asset_routes import router as asset_router
from fastapi import FastAPI
from app.api.analytics_routes import (router as analytics_router)
from app.api.portfolio_routes import router as portfolio_router
from app.api.transaction_routes import (router as transaction_router)
from app.api.holdings_routes import (router as holdings_router)
from app.api.diversification_routes import (router as diversification_router)

app = FastAPI(
    title="Stock Portfolio Analytics Platform"
)

app.include_router(portfolio_router)
app.include_router(asset_router)
app.include_router(analytics_router)
app.include_router(transaction_router)
app.include_router(holdings_router)
app.include_router(valuation_router)
app.include_router(diversification_router)
@app.get("/")
def root():
    return {
        "message": "Stock Portfolio Analytics Platform"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }