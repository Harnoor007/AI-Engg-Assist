from app.clients.vector_client import VectorClient
from app.services.embedding_service import EmbeddingService


class DocumentService:

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_client: VectorClient,
    ):
        self.embedding_service = embedding_service
        self.vector_client = vector_client

    async def store_text(
        self,
        text: str,
    ):

        embedding = await self.embedding_service.generate_embedding(
            text
        )

        self.vector_client.store_embedding(
            embedding=embedding,
            payload={
                "text": text,
            },
        )