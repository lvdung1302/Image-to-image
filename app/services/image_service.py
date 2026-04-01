import logging
import time
from typing import Optional

from dto import (
    ImageGenerationRequest,
    ImageGenerationResponse,
    BatchImageRequest,
    BatchImageResponse,
    DirectFluxRequest,
)
from agents import ImagePromptAgent
from services.leonardo_service import leonardo_service

logger = logging.getLogger(__name__)


class ImageService:
    """
    Orchestrator service that combines AI prompt enhancement with FLUX generation
    """
    
    async def generate_with_enhancement(
        self,
        request: ImageGenerationRequest
    ) -> ImageGenerationResponse:
        """
        Generate image with AI-enhanced prompt
        
        Pipeline:
        1. AI Agent enhances the prompt (or generates product marketing prompt)
        2. FLUX generates the image
        
        Args:
            request: Image generation request with enhancement config
            
        Returns:
            ImageGenerationResponse with enhanced prompt info
        """
        total_start = time.time()
        
        try:
            # Stage 1: AI Prompt Enhancement
            logger.info(f"Enhancing prompt: {request.prompt[:100]}...")
            
            llm_provider = None
            if request.enhancement_config:
                llm_provider = request.enhancement_config.llm_provider
            
            agent = ImagePromptAgent(llm_provider=llm_provider)
            
            # Convert product_marketing to dict if present
            product_marketing_dict = None
            if request.product_marketing:
                product_marketing_dict = {
                    "brand_name": request.product_marketing.brand_name,
                    "product_name": request.product_marketing.product_name,
                    "product_capacity": request.product_marketing.product_capacity,
                    "gift_description": request.product_marketing.gift_description,
                    "voucher_discount": request.product_marketing.voucher_discount,
                    "theme": request.product_marketing.theme,
                }
            
            enhanced_result = await agent.process_prompt(
                request.prompt,
                request.enhancement_config,
                product_marketing_dict
            )
            
            logger.info(
                f"Prompt enhanced in {enhanced_result.processing_time:.2f}s: "
                f"{enhanced_result.enhanced_prompt[:100]}..."
            )
            
            # Stage 2: Image Generation with Leonardo.ai
            # Use Leonardo.ai for ALL image generation (no manual composition)
            
            if request.product_marketing:
                # PRODUCT MARKETING: Use Leonardo.ai with product + gift images as references
                logger.info("Using Leonardo.ai for product marketing banner generation")
                
                leonardo_request = DirectFluxRequest(
                    prompt=enhanced_result.enhanced_prompt,
                    parameters=request.parameters,
                    input_image=request.product_marketing.base_image,  # Product image as primary reference
                    gift_image=request.product_marketing.gift_image    # Gift image as secondary reference
                )
                
                leonardo_response = await leonardo_service.generate_image(leonardo_request)
                
                total_time = time.time() - total_start
                
                if leonardo_response.success:
                    return ImageGenerationResponse(
                        success=True,
                        image_base64=leonardo_response.image_base64,
                        enhanced_prompt_info=enhanced_result,
                        generation_time=leonardo_response.generation_time,
                        total_time=total_time
                    )
                else:
                    return ImageGenerationResponse(
                        success=False,
                        enhanced_prompt_info=enhanced_result,
                        error=leonardo_response.error,
                        generation_time=leonardo_response.generation_time,
                        total_time=total_time
                    )
            
            else:
                # REGULAR IMAGE: Use Leonardo.ai directly
                input_image = request.input_image if request.input_image else None
                
                leonardo_request = DirectFluxRequest(
                    prompt=enhanced_result.enhanced_prompt,
                    parameters=request.parameters,
                    input_image=input_image,
                    gift_image=None
                )
                
                leonardo_response = await leonardo_service.generate_image(leonardo_request)
                
                total_time = time.time() - total_start
                
                if leonardo_response.success:
                    return ImageGenerationResponse(
                        success=True,
                        image_base64=leonardo_response.image_base64,
                        enhanced_prompt_info=enhanced_result,
                        generation_time=leonardo_response.generation_time,
                        total_time=total_time
                    )
                else:
                    return ImageGenerationResponse(
                        success=False,
                        enhanced_prompt_info=enhanced_result,
                        error=leonardo_response.error,
                        generation_time=leonardo_response.generation_time,
                        total_time=total_time
                    )
                
        except Exception as e:
            logger.exception(f"Image generation with enhancement failed: {e}")
            return ImageGenerationResponse(
                success=False,
                error=str(e),
                total_time=time.time() - total_start
            )
    
    async def generate_batch(
        self,
        request: BatchImageRequest
    ) -> BatchImageResponse:
        """
        Generate multiple images with AI enhancement
        
        Args:
            request: Batch image generation request
            
        Returns:
            BatchImageResponse with all results
        """
        start_time = time.time()
        
        # Create individual requests
        tasks = []
        for prompt in request.prompts:
            single_request = ImageGenerationRequest(
                prompt=prompt,
                parameters=request.parameters,
                enhancement_config=request.enhancement_config
            )
            tasks.append(self.generate_with_enhancement(single_request))
        
        # Execute sequentially with delay to avoid rate limiting
        results = []
        for i, task in enumerate(tasks):
            if i > 0:
                # Add delay between requests
                import asyncio
                await asyncio.sleep(4)
            result = await task
            results.append(result)
        
        # Aggregate results
        successful = sum(1 for r in results if r.success)
        failed = len(results) - successful
        total_time = time.time() - start_time
        
        return BatchImageResponse(
            success=successful > 0,
            images=results,
            total_images=len(results),
            successful_images=successful,
            failed_images=failed,
            total_time=total_time
        )


# Singleton instance
image_service = ImageService()
