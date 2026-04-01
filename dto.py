from pydantic import BaseModel, Field
from typing import Optional, Literal


# ============================================================================
# Leonardo.ai DTOs
# ============================================================================

class LeonardoGenerationParams(BaseModel):
    """Leonardo.ai image generation parameters"""
    width: int = Field(default=1200, ge=256, le=2048)
    height: int = Field(default=1200, ge=256, le=2048)
    num_inference_steps: Optional[int] = Field(default=None, ge=1, le=50, description="Optional: inference steps (if supported)")
    guidance_scale: Optional[float] = Field(default=None, ge=0, le=20, description="Optional: guidance scale (if supported)")
    seed: Optional[int] = Field(default=None, description="Random seed for reproducibility")


class ProductMarketingInput(BaseModel):
    """Input for product marketing image generation"""
    brand_name: str = Field(..., description="Brand name to display")
    product_name: str = Field(..., description="Product name")
    product_capacity: str = Field(..., description="Product capacity/volume (e.g., '500ml', '1L')")
    gift_description: str = Field(..., description="Description of promotional gift")
    voucher_discount: str = Field(default="20%", description="Voucher discount (e.g., '20%', '30%', '50%')")
    theme: str = Field(default="Tết", description="Marketing theme: 'Tết', 'Valentine', 'Christmas', 'Summer', etc.")
    base_image: Optional[str] = Field(default=None, description="Base64 encoded product image")
    gift_image: Optional[str] = Field(default=None, description="Base64 encoded gift image")


# ============================================================================
# Agent DTOs
# ============================================================================

class PromptEnhancementConfig(BaseModel):
    """Configuration for prompt enhancement pipeline"""
    enable_translation: bool = Field(default=True, description="Translate non-English prompts to English")
    enable_style_filter: bool = Field(default=True, description="Apply style consistency filters")
    enable_enhancement: bool = Field(default=True, description="Enhance prompt with details")
    llm_provider: Optional[Literal["openai", "anthropic", "gemini"]] = Field(
        default=None, 
        description="LLM provider (uses default if not specified)"
    )


class EnhancedPrompt(BaseModel):
    """Result of prompt enhancement pipeline"""
    original_prompt: str
    enhanced_prompt: str
    detected_language: str
    translation_applied: bool
    style_filter_applied: bool
    enhancement_applied: bool
    processing_time: float


# ============================================================================
# Image Generation DTOs
# ============================================================================

class ImageGenerationRequest(BaseModel):
    """Request for AI-enhanced image generation"""
    prompt: str = Field(..., min_length=1, max_length=2000, description="Original prompt (any language)")
    parameters: Optional[LeonardoGenerationParams] = None
    enhancement_config: Optional[PromptEnhancementConfig] = None
    input_image: Optional[str] = Field(default=None, description="Base64 encoded input image for image-to-image")
    product_marketing: Optional[ProductMarketingInput] = Field(default=None, description="Product marketing specific inputs")


class ImageGenerationResponse(BaseModel):
    """Response for image generation"""
    success: bool
    image_base64: Optional[str] = None
    enhanced_prompt_info: Optional[EnhancedPrompt] = None
    error: Optional[str] = None
    generation_time: Optional[float] = None
    total_time: Optional[float] = None


class BatchImageRequest(BaseModel):
    """Batch image generation request"""
    prompts: list[str] = Field(..., min_items=1, max_items=10)
    parameters: Optional[LeonardoGenerationParams] = None
    enhancement_config: Optional[PromptEnhancementConfig] = None


class BatchImageResponse(BaseModel):
    """Batch image generation response"""
    success: bool
    images: list[ImageGenerationResponse]
    total_images: int
    successful_images: int
    failed_images: int
    total_time: float


# ============================================================================
# Direct Leonardo DTOs (without AI enhancement)
# ============================================================================

class DirectFluxRequest(BaseModel):
    """Direct Leonardo generation without AI enhancement"""
    prompt: str = Field(..., min_length=1, max_length=2000)
    parameters: Optional[LeonardoGenerationParams] = None
    input_image: Optional[str] = Field(default=None, description="Base64 encoded input image for image-to-image")
    gift_image: Optional[str] = Field(default=None, description="Base64 encoded gift image for product marketing")


class DirectFluxResponse(BaseModel):
    """Direct Leonardo generation response"""
    success: bool
    image_base64: Optional[str] = None
    prompt: str
    error: Optional[str] = None
    generation_time: Optional[float] = None
