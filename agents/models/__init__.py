import logging
from typing import Literal, Optional

from config import settings
from .base import BaseLLM
from .openai_llm import OpenAILLM
from .anthropic_llm import AnthropicLLM
from .gemini_llm import GeminiLLM

logger = logging.getLogger(__name__)


def get_llm(
    provider: Optional[Literal["openai", "anthropic", "gemini"]] = None
) -> BaseLLM:
    """
    Factory function to get LLM instance
    
    Args:
        provider: LLM provider name (uses default from settings if None)
        
    Returns:
        BaseLLM instance
        
    Raises:
        ValueError: If provider is invalid or API key is missing
    """
    provider = provider or settings.default_llm_provider
    
    if provider == "openai":
        if not settings.openai_api_key:
            raise ValueError("OpenAI API key is not configured")
        llm = OpenAILLM(
            api_key=settings.openai_api_key,
            model=settings.openai_model,
            timeout=settings.openai_timeout
        )
    elif provider == "anthropic":
        if not settings.anthropic_api_key:
            raise ValueError("Anthropic API key is not configured")
        llm = AnthropicLLM(
            api_key=settings.anthropic_api_key,
            model=settings.anthropic_model,
            timeout=settings.anthropic_timeout
        )
    elif provider == "gemini":
        if not settings.google_api_key:
            raise ValueError("Google API key is not configured")
        llm = GeminiLLM(
            api_key=settings.google_api_key,
            model=settings.gemini_model,
            timeout=settings.gemini_timeout
        )
    else:
        raise ValueError(f"Unknown LLM provider: {provider}")
    
    if not llm.validate_api_key():
        raise ValueError(f"Invalid API key format for {provider}")
    
    logger.info(f"Initialized {provider} LLM with model {llm.model}")
    return llm


__all__ = ["BaseLLM", "OpenAILLM", "AnthropicLLM", "GeminiLLM", "get_llm"]
