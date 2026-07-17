from fastapi import FastAPI

from app.api.v1.health import router as health_router
from app.api.v1.test_db import router as test_router

app = FastAPI(
    title="AI Engineering Assistant"
)

app.include_router(health_router)
app.include_router(test_router)

@app.get("/")
def root():
    return {
        "message": "Backend running"
    }