from uuid import UUID

from app.clients.gemini_client import GeminiClient
from app.services.conversation_service import ConversationService
from app.services.message_service import MessageService

from app.prompting.prompt_builder import PromptBuilder


class ChatService:

    def __init__(
        self,
        gemini_client,
        conversation_service,
        message_service,
        prompt_builder: PromptBuilder,
    ):

        self.gemini_client = gemini_client
        self.conversation_service = conversation_service
        self.message_service = message_service
        self.prompt_builder = prompt_builder

    async def chat(
        self,
        user_id: UUID,
        conversation_id,
        message: str,
    ):

        # Create conversation if needed
        if conversation_id is None:
            conversation = await self.conversation_service.create_conversation(
                user_id
            )
            conversation_id = conversation.id

        # Save user message
        await self.message_service.save_user_message(
            conversation_id,
            message,
        )

        # Load history
        history = await self.message_service.get_messages(
            conversation_id
        )

        # Convert to Gemini format
        gemini_messages = self.prompt_builder.build(
            history
        )

        # Generate response
        ai_response = await self.gemini_client.generate(
            gemini_messages
        )

        # Save AI response
        await self.message_service.save_assistant_message(
            conversation_id,
            ai_response,
        )

        return {
            "conversation_id": conversation_id,
            "response": ai_response,
        }