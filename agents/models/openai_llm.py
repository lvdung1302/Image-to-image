import logging
from typing import Optional
from openai import AsyncOpenAI

from .base import BaseLLM

logger = logging.getLogger(__name__)


class OpenAILLM(BaseLLM):
    """OpenAI LLM implementation"""
    
    def __init__(self, api_key: str, model: str = "gpt-4o", timeout: int = 60):
        super().__init__(api_key, model, timeout)
        self.client = AsyncOpenAI(api_key=api_key, timeout=timeout)
    
    async def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        """Generate text using OpenAI API"""
        try:
            messages = []
            
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            
            messages.append({"role": "user", "content": prompt})
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            raise
    
    def validate_api_key(self) -> bool:
        """Validate OpenAI API key format"""
        return self.api_key.startswith("sk-")
    
    @property
    def provider_name(self) -> str:
        return "openai"
