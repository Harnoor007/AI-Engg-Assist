from fastapi import APIRouter, Depends

from app.dependencies.services import get_chat_service
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService

from app.dependencies.auth import get_current_user
from app.models.user import User

from fastapi.responses import StreamingResponse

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

