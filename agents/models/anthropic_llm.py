import logging
from typing import Optional
from anthropic import AsyncAnthropic

from .base import BaseLLM

logger = logging.getLogger(__name__)


class AnthropicLLM(BaseLLM):
    """Anthropic (Claude) LLM implementation"""
    
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-20250514", timeout: int = 60):
        super().__init__(api_key, model, timeout)
        self.client = AsyncAnthropic(api_key=api_key, timeout=timeout)
    
    async def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        """Generate text using Anthropic API"""
        try:
            response = await self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt or "",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return response.content[0].text.strip()
            
        except Exception as e:
            logger.error(f"Anthropic API error: {e}")
            raise
    
    def validate_api_key(self) -> bool:
        """Validate Anthropic API key format"""
        return self.api_key.startswith("sk-ant-")
    
    @property
    def provider_name(self) -> str:
        return "anthropic"
