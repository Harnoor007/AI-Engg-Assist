from fastapi import FastAPI

from app.api.router import api_router
from app.handlers import register_exception_handlers

app = FastAPI(
    title="AI Engineering Assistant",
)

register_exception_handlers(app)

app.include_router(api_router)