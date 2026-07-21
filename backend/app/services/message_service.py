from app.repositories.message_repository import MessageRepository


class MessageService:

    def __init__(
        self,
        repository: MessageRepository,
    ):
        self.repository = repository

    async def save_user_message(
        self,
        conversation_id,
        content: str,
    ):
        return await self.repository.create_message(
            conversation_id=conversation_id,
            role="user",
            content=content,
        )

    async def save_assistant_message(
        self,
        conversation_id,
        content: str,
    ):
        return await self.repository.create_message(
            conversation_id=conversation_id,
            role="assistant",
            content=content,
        )

    async def get_messages(
        self,
        conversation_id,
    ):
        return await self.repository.get_conversation_messages(
            conversation_id
        )