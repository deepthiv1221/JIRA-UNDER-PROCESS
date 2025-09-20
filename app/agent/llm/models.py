"""LLM model configurations and factory functions."""
from functools import lru_cache
from typing import Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from ..config.settings import settings
import os

@lru_cache()
def get_llm(
    model_name: Optional[str] = None,
    temperature: Optional[float] = None,
    max_tokens: Optional[int] = None,
) -> ChatGoogleGenerativeAI:
    """Get a configured LLM instance."""
    return ChatGoogleGenerativeAI(
        model=model_name or "gemini-1.5-flash",
        temperature=temperature if temperature is not None else 0.7,
        google_api_key=os.getenv("GEMINI_API_KEY")
    )
