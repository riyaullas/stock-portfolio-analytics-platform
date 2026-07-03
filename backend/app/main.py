from fastapi import FastAPI

app = FastAPI(
    title="Stock Portfolio Analytics Platform"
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