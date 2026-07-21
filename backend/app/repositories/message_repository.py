from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.message import Message
from app.repositories.base_repository import BaseRepository


class MessageRepository(BaseRepository[Message]):

    def __init__(
        self,
        db: AsyncSession,
    ):
        super().__init__(
            db=db,
            model=Message,
        )

    async def get_conversation_messages(
        self,
        conversation_id,
    ):

        result = await self.db.execute(
            select(Message)
            .where(
                Message.conversation_id == conversation_id
            )
            .order_by(Message.created_at)
        )

        return result.scalars().all()

    async def create_message(
    self,
    conversation_id,
    role: str,
    content: str,
    ):
        message = Message(
            conversation_id=conversation_id,
            role=role,
            content=content,
        )

        return await self.create(message)