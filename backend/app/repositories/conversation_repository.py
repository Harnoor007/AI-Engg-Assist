from sqlalchemy.ext.asyncio import AsyncSession

from app.models.conversation import Conversation
from app.repositories.base_repository import BaseRepository


class ConversationRepository(BaseRepository[Conversation]):

    def __init__(
        self,
        db: AsyncSession,
    ):
        super().__init__(
            db=db,
            model=Conversation,
        )