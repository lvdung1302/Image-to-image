import os
from typing import Literal
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support"""
    
    # Service
    service_name: str = "flux-image-agent"
    service_port: int = 8088
    service_api_key: str = ""
    log_level: str = "INFO"
    
    # Leonardo.ai Configuration
    leonardo_api_key: str = ""
    leonardo_model: str = "nano-banana-2"
    leonardo_timeout: int = 120
    leonardo_max_retries: int = 3
    leonardo_retry_delay: int = 4
    leonardo_style_id: str = ""  # Optional: Style preset ID
    
    # AI Provider
    default_llm_provider: Literal["openai", "anthropic", "gemini"] = "gemini"
    
    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-4o"
    openai_timeout: int = 60
    
    # Anthropic
    anthropic_api_key: str = ""
    anthropic_model: str = "claude-sonnet-4-20250514"
    anthropic_timeout: int = 60
    
    # Google Gemini
    google_api_key: str = ""
    gemini_model: str = "gemini-2.0-flash-exp"
    gemini_timeout: int = 60
    
    # Agent Configuration
    enable_prompt_enhancement: bool = True
    enable_translation: bool = True
    enable_style_filter: bool = True
    max_prompt_length: int = 2000
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()


# Leonardo.ai default parameters
LEONARDO_DEFAULT_PARAMS = {
    "width": 1200,
    "height": 1200,
}
