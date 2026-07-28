from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.database import get_db
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService

from app.clients.gemini_client import GeminiClient
from app.dependencies.clients import get_gemini_client
from app.services.chat_service import ChatService

from app.repositories.conversation_repository import ConversationRepository
from app.services.conversation_service import ConversationService

from app.repositories.message_repository import MessageRepository
from app.services.message_service import MessageService

from app.services.embedding_service import EmbeddingService

from app.dependencies.prompting import get_prompt_builder
from app.prompting.prompt_builder import PromptBuilder

from app.ai.pipeline import AIPipeline
from app.dependencies.ai import get_ai_pipeline

from app.clients.vector_client import VectorClient
from app.dependencies.vector import get_vector_client
from app.services.document_service import DocumentService


def get_user_repository(
    db: AsyncSession = Depends(get_db),
) -> UserRepository:
    return UserRepository(db)


def get_auth_service(
    repository: UserRepository = Depends(get_user_repository),
) -> AuthService:
    return AuthService(repository)

def get_conversation_repository(
    db: AsyncSession = Depends(get_db),
) -> ConversationRepository:

    return ConversationRepository(db)


def get_conversation_service(
    repository: ConversationRepository = Depends(
        get_conversation_repository
    ),
) -> ConversationService:

    return ConversationService(repository)

def get_message_repository(
    db: AsyncSession = Depends(get_db),
) -> MessageRepository:

    return MessageRepository(db)


def get_message_service(
    repository: MessageRepository = Depends(
        get_message_repository
    ),
) -> MessageService:

    return MessageService(repository)


def get_chat_service(
    ai_pipeline: AIPipeline = Depends(get_ai_pipeline),
    conversation_service: ConversationService = Depends(get_conversation_service),
    message_service: MessageService = Depends(get_message_service),
) -> ChatService:

    return ChatService(
        ai_pipeline=ai_pipeline,
        conversation_service=conversation_service,
        message_service=message_service,
    )

def get_embedding_service(
    gemini_client: GeminiClient = Depends(get_gemini_client),
) -> EmbeddingService:

    return EmbeddingService(gemini_client)

def get_document_service(
    embedding_service: EmbeddingService = Depends(get_embedding_service),
    vector_client: VectorClient = Depends(get_vector_client),
) -> DocumentService:

    return DocumentService(
        embedding_service=embedding_service,
        vector_client=vector_client,
    )
