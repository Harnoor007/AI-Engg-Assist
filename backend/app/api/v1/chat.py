from fastapi import APIRouter, Depends

from app.dependencies.services import get_chat_service
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService

from app.dependencies.auth import get_current_user
from app.models.user import User

from fastapi.responses import StreamingResponse

from app.clients.vector_client import VectorClient
from app.dependencies.vector import get_vector_client

from app.services.embedding_service import EmbeddingService
from app.dependencies.services import get_embedding_service

from app.schemas.document import DocumentRequest
from app.services.document_service import DocumentService
from app.dependencies.services import get_document_service

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

@router.post(
    "",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    service: ChatService = Depends(get_chat_service),
):

    result = await service.chat(
        user_id=current_user.id,
        conversation_id=request.conversation_id,
        message=request.message,
    )

    return ChatResponse(
        conversation_id=result["conversation_id"],
        response=result["response"],
    )

@router.post("/stream-test")
async def stream_test(
    service: ChatService = Depends(get_chat_service),
):

    async def generator():

        messages = [
            {
                "role": "user",
                "content": "Write a paragraph about AI."
            }
        ]

        async for chunk in service.gemini_client.generate_stream(
            messages
        ):
            yield chunk

    return StreamingResponse(
        generator(),
        media_type="text/plain",
    )

@router.get("/vector")
async def vector_status(
    client: VectorClient = Depends(get_vector_client),
):
    collections = client.client.get_collections()

    return {
        "collections": [
            c.name
            for c in collections.collections
        ]
    }

@router.get("/embedding-test")
async def embedding_test(
    service: EmbeddingService = Depends(
        get_embedding_service
    ),
):

    embedding = await service.generate_embedding(
        "FastAPI is a Python framework."
    )

    return {
        "dimensions": len(embedding),
        "preview": embedding[:5],
    }

@router.post("/documents")
async def upload_document(
    request: DocumentRequest,
    service: DocumentService = Depends(
        get_document_service
    ),
):

    await service.store_text(
        request.text
    )

    return {
        "message": "Document stored successfully."
    }
