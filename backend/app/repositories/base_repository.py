from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

T = TypeVar("T")


class BaseRepository(Generic[T]):

    def __init__(
        self,
        db: AsyncSession,
        model: type[T],
    ):
        self.db = db
        self.model = model

    async def create(
        self,
        obj: T,
    ) -> T:

        self.db.add(obj)

        await self.db.commit()

        await self.db.refresh(obj)

        return obj

    async def get_by_id(
        self,
        obj_id,
    ):

        result = await self.db.execute(
            select(self.model).where(
                self.model.id == obj_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self):

        result = await self.db.execute(
            select(self.model)
        )

        return result.scalars().all()

    async def delete(
        self,
        obj: T,
    ):

        await self.db.delete(obj)

        await self.db.commit()