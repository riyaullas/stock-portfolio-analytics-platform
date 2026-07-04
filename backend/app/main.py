from fastapi import FastAPI

from app.api.portfolio_routes import router as portfolio_router

app = FastAPI(
    title="Stock Portfolio Analytics Platform"
)

app.include_router(
    portfolio_router
)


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