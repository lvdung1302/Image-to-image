import logging
import time
from typing import Optional, Literal

from dto import EnhancedPrompt, PromptEnhancementConfig
from .models import get_llm
from .prompt_engineering import (
    LANGUAGE_DETECTION_PROMPT,
    TRANSLATION_PROMPT,
    STYLE_FILTER_PROMPT,
    ENHANCEMENT_PROMPT,
)

logger = logging.getLogger(__name__)


class ImagePromptAgent:
    """
    AI Agent for intelligent prompt enhancement pipeline
    
    Pipeline stages:
    1. Language Detection → Detect input language
    2. Translation → Translate to English if needed
    3. Enhancement → Add rich visual details
    4. Style Filter → Apply consistency modifiers
    """
    
    def __init__(self, llm_provider: Optional[Literal["openai", "anthropic", "gemini"]] = None):
        """
        Initialize the agent with specified LLM provider
        
        Args:
            llm_provider: LLM provider to use (uses default if None)
        """
        self.llm = get_llm(llm_provider)
        logger.info(f"ImagePromptAgent initialized with {self.llm.provider_name}")
    
    async def detect_language(self, prompt: str) -> str:
        """
        Detect the language of the input prompt
        
        Args:
            prompt: Input prompt
            
        Returns:
            ISO 639-1 language code (e.g., 'en', 'vi', 'fr')
        """
        try:
            detection_prompt = LANGUAGE_DETECTION_PROMPT.format(prompt=prompt)
            result = await self.llm.generate(
                prompt=detection_prompt,
                temperature=0.1,
                max_tokens=10
            )
            
            # Extract language code (should be 2 letters)
            lang_code = result.strip().lower()[:2]
            logger.info(f"Detected language: {lang_code}")
            return lang_code
            
        except Exception as e:
            logger.error(f"Language detection failed: {e}")
            return "en"  # Default to English on error
    
    async def translate_to_english(self, prompt: str) -> str:
        """
        Translate prompt to English if needed
        
        Args:
            prompt: Input prompt in any language
            
        Returns:
            Translated prompt in English
        """
        try:
            translation_prompt = TRANSLATION_PROMPT.format(prompt=prompt)
            result = await self.llm.generate(
                prompt=translation_prompt,
                temperature=0.3,
                max_tokens=500
            )
            
            translated = result.strip()
            logger.info(f"Translated prompt: {translated[:100]}...")
            return translated
            
        except Exception as e:
            logger.error(f"Translation failed: {e}")
            return prompt  # Return original on error
    
    async def enhance_prompt(self, prompt: str) -> str:
        """
        Enhance prompt with rich visual details
        
        Args:
            prompt: Input prompt (should be in English)
            
        Returns:
            Enhanced prompt with added details
        """
        try:
            enhancement_prompt = ENHANCEMENT_PROMPT.format(prompt=prompt)
            result = await self.llm.generate(
                prompt=enhancement_prompt,
                temperature=0.7,
                max_tokens=800
            )
            
            enhanced = result.strip()
            logger.info(f"Enhanced prompt: {enhanced[:100]}...")
            return enhanced
            
        except Exception as e:
            logger.error(f"Enhancement failed: {e}")
            return prompt  # Return original on error
    
    async def apply_style_filter(self, prompt: str) -> str:
        """
        Apply style consistency filters to prompt
        
        Args:
            prompt: Input prompt
            
        Returns:
            Prompt with style modifiers appended
        """
        try:
            style_prompt = STYLE_FILTER_PROMPT.format(prompt=prompt)
            result = await self.llm.generate(
                prompt=style_prompt,
                temperature=0.2,
                max_tokens=600
            )
            
            styled = result.strip()
            logger.info(f"Applied style filter: {styled[:100]}...")
            return styled
            
        except Exception as e:
            logger.error(f"Style filter failed: {e}")
            # Fallback: manually append style modifiers
            style_suffix = (
                ", consistent 2D illustration style throughout entire image, "
                "flat art, anime aesthetic, unified art direction, "
                "clean anatomy, well-proportioned bodies, correct human proportions, "
                "NOT 3D render, NOT photorealistic, NOT mixed media"
            )
            return prompt + style_suffix
    
    async def process_prompt(
        self,
        prompt: str,
        config: Optional[PromptEnhancementConfig] = None,
        product_marketing: Optional[dict] = None
    ) -> EnhancedPrompt:
        """
        Run the complete prompt enhancement pipeline
        
        Pipeline:
        1. Check if product marketing mode
        2. Detect language
        3. Translate to English (if needed)
        4. Enhance with details (if enabled)
        5. Apply style filters (if enabled)
        
        Args:
            prompt: Original user prompt
            config: Enhancement configuration
            product_marketing: Product marketing specific inputs
            
        Returns:
            EnhancedPrompt with processing details
        """
        start_time = time.time()
        
        # Use default config if not provided
        if config is None:
            config = PromptEnhancementConfig()
        
        original_prompt = prompt
        current_prompt = prompt
        
        # Special handling for product marketing
        if product_marketing:
            current_prompt = await self.generate_product_marketing_prompt(product_marketing)
            detected_language = "en"
            translation_applied = False
            enhancement_applied = True
            style_filter_applied = False
        else:
            # Stage 1: Language Detection
            detected_language = await self.detect_language(current_prompt)
            translation_applied = False
            
            # Stage 2: Translation (if needed and enabled)
            if config.enable_translation and detected_language != "en":
                current_prompt = await self.translate_to_english(current_prompt)
                translation_applied = True
            
            # Stage 3: Enhancement (if enabled)
            enhancement_applied = False
            if config.enable_enhancement:
                current_prompt = await self.enhance_prompt(current_prompt)
                enhancement_applied = True
            
            # Stage 4: Style Filter (if enabled)
            style_filter_applied = False
            if config.enable_style_filter:
                current_prompt = await self.apply_style_filter(current_prompt)
                style_filter_applied = True
        
        processing_time = time.time() - start_time
        
        result = EnhancedPrompt(
            original_prompt=original_prompt,
            enhanced_prompt=current_prompt,
            detected_language=detected_language,
            translation_applied=translation_applied,
            style_filter_applied=style_filter_applied,
            enhancement_applied=enhancement_applied,
            processing_time=processing_time
        )
        
        logger.info(
            f"Prompt processing complete in {processing_time:.2f}s "
            f"(translation={translation_applied}, enhancement={enhancement_applied}, "
            f"style={style_filter_applied})"
        )
        
        return result
    
    async def generate_product_marketing_prompt(self, product_info: dict) -> str:
        """
        Generate specialized prompt for product marketing banner
        
        Args:
            product_info: Dictionary with brand_name, product_name, product_capacity, 
                         gift_description, voucher_discount, theme
            
        Returns:
            Complete marketing banner generation prompt
        """
        try:
            from .prompt_engineering import PRODUCT_MARKETING_PROMPT
            
            # Extract all required fields with defaults
            brand_name = product_info.get("brand_name", "Brand")
            product_name = product_info.get("product_name", "Product")
            product_capacity = product_info.get("product_capacity", "500ml")
            gift_description = product_info.get("gift_description", "Gift item")
            voucher_discount = product_info.get("voucher_discount", "20%")
            theme = product_info.get("theme", "Tết")
            
            # Format marketing prompt with all details
            marketing_prompt = PRODUCT_MARKETING_PROMPT.format(
                brand_name=brand_name,
                product_name=product_name,
                product_capacity=product_capacity,
                gift_description=gift_description,
                voucher_discount=voucher_discount,
                theme=theme
            )
            
            result = await self.llm.generate(
                prompt=marketing_prompt,
                temperature=0.7,
                max_tokens=1500
            )
            
            enhanced_prompt = result.strip()
            logger.info(f"Generated product marketing prompt: {enhanced_prompt[:200]}...")
            
            return enhanced_prompt
            
        except Exception as e:
            logger.error(f"Product marketing prompt generation failed: {e}")
            # Fallback to simple prompt
            brand_name = product_info.get("brand_name", "Brand")
            product_name = product_info.get("product_name", "Product")
            product_capacity = product_info.get("product_capacity", "500ml")
            theme = product_info.get("theme", "Tết")
            
            return (
                f"1200x1200px Vietnamese e-commerce product marketing banner for {theme} theme. "
                f"Top: {brand_name} logo with 'CỬA HÀNG CHÍNH HÃNG' text. "
                f"Below logo: '{product_name}' in large decorative banner. "
                f"Right side: Product image (largest element). "
                f"Near product: '{product_capacity}' badge floating separately. "
                f"Left side: Voucher badge and gift item. "
                f"Bottom-left: Disclaimer text. "
                f"Festive {theme} background with decorations. "
                "Professional e-commerce style, clean layout."
            )
