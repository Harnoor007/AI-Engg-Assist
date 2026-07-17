from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.database import get_db

router = APIRouter()


@router.get("/db-test")
async def db_test(
    db: AsyncSession = Depends(get_db),
):

    result = await db.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "value": result.scalar()
    }