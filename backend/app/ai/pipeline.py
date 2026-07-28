from app.clients.gemini_client import GeminiClient
from app.prompting.prompt_builder import PromptBuilder


class AIPipeline:

    def __init__(
        self,
        prompt_builder: PromptBuilder,
        gemini_client: GeminiClient,
    ):
        self.prompt_builder = prompt_builder
        self.gemini_client = gemini_client

    async def generate(
        self,
        history,
    ) -> str:
        """
        Generate a response from the conversation history.
        """

        prompt = self.prompt_builder.build(history)

        response = await self.gemini_client.generate(prompt)

        return response