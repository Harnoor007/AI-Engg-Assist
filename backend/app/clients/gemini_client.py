from google import genai
from google.genai import types

from app.core.config import settings


class GeminiClient:
    """
    Wrapper around the Gemini API.
    """

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GOOGLE_API_KEY
        )

        self.model = "gemini-3.5-flash"

    async def generate(
        self,
        messages: list[dict],
    ) -> str:

        contents = []

        for message in messages:

            role = "user"

            if message["role"] == "assistant":
                role = "model"

            contents.append(
                types.Content(
                    role=role,
                    parts=[
                        types.Part(
                            text=message["content"]
                        )
                    ]
                )
            )

        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
        )

        return response.text

    async def generate_stream(
        self,
        messages: list[dict],
    ):
        """
        Stream a response from Gemini.
        """

        contents = []

        for message in messages:

            role = "user"

            if message["role"] == "assistant":
                role = "model"

            contents.append(
                types.Content(
                    role=role,
                parts=[
                    types.Part(
                        text=message["content"]
                        )
                    ]
                )
            )

        stream = self.client.models.generate_content_stream(
            model=self.model,
            contents=contents,
        )

        for chunk in stream:

            if chunk.text:
                yield chunk.text

    async def embed(
        self,
        text: str,
    ) -> list[float]:
        """
        Generate an embedding for text.
        """

        response = await self.client.aio.models.embed_content(
            model=settings.EMBEDDING_MODEL,
            contents=text,
            config=types.EmbedContentConfig(
                output_dimensionality=settings.EMBEDDING_DIMENSIONS,
            ),
        )

        return response.embeddings[0].values