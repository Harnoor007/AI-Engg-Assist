from app.clients.gemini_client import GeminiClient


class EmbeddingService:

    def __init__(
        self,
        gemini_client: GeminiClient,
    ):
        self.gemini_client = gemini_client

    async def generate_embedding(
        self,
        text: str,
    ) -> list[float]:

        return await self.gemini_client.embed(text)