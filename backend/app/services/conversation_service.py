from uuid import UUID

from app.models.conversation import Conversation
from app.repositories.conversation_repository import ConversationRepository


class ConversationService:

    def __init__(
        self,
        repository: ConversationRepository,
    ):
        self.repository = repository

    async def create_conversation(
        self,
        user_id: UUID,
    ) -> Conversation:

        conversation = Conversation(
            user_id=user_id,
            title="New Chat",
        )

        return await self.repository.create(conversation)