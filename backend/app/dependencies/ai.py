from fastapi import Depends

from app.ai.pipeline import AIPipeline
from app.clients.gemini_client import GeminiClient
from app.dependencies.clients import get_gemini_client
from app.dependencies.prompting import get_prompt_builder
from app.prompting.prompt_builder import PromptBuilder


def get_ai_pipeline(
    prompt_builder: PromptBuilder = Depends(get_prompt_builder),
    gemini_client: GeminiClient = Depends(get_gemini_client),
) -> AIPipeline:

    return AIPipeline(
        prompt_builder=prompt_builder,
        gemini_client=gemini_client,
    )