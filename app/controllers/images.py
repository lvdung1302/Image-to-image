import logging
import base64
from io import BytesIO
from urllib.parse import quote
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from typing import Optional

from dto import (
    ImageGenerationRequest,
    ImageGenerationResponse,
    BatchImageRequest,
    BatchImageResponse,
    DirectFluxRequest,
    DirectFluxResponse,
)
from app.services import image_service
from services.leonardo_service import leonardo_service

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post(
    "/generate",
    summary="Generate image with AI-enhanced prompt",
    description="""
    Generate an image using AI-enhanced prompt pipeline + Leonardo.ai model.
    Returns the image file directly (PNG format).
    
    Supports Vietnamese and other Unicode characters.
    
    **Example:**
    ```json
    {
      "prompt": "Một cô gái đang đọc sách trong thư viện"
    }
    ```
    """
)
async def generate_image(request: ImageGenerationRequest):
    """Generate image with AI-enhanced prompt and return as PNG file"""
    try:
        logger.info(f"Generating image with AI enhancement: {request.prompt[:100]}...")
        result = await image_service.generate_with_enhancement(request)
        
        if not result.success:
            raise HTTPException(
                status_code=500,
                detail={
                    "message": "Image generation failed",
                    "error": result.error,
                    "enhanced_prompt_info": result.enhanced_prompt_info.model_dump() if result.enhanced_prompt_info else None
                }
            )
        
        # Decode base64 to bytes
        image_bytes = base64.b64decode(result.image_base64)
        
        # Return as streaming response (PNG file)
        # URL-encode prompts to handle Vietnamese/Unicode characters in headers
        return StreamingResponse(
            BytesIO(image_bytes),
            media_type="image/png",
            headers={
                "Content-Disposition": "attachment; filename=generated_image.png",
                "X-Generation-Time": str(result.generation_time),
                "X-Total-Time": str(result.total_time),
                "X-Original-Prompt": quote(request.prompt[:100]),
                "X-Enhanced-Prompt": quote(result.enhanced_prompt_info.enhanced_prompt[:100]) if result.enhanced_prompt_info else "",
            }
        )
        
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.exception(f"Unexpected error in generate_image: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/generate-batch",
    response_model=BatchImageResponse,
    summary="Generate multiple images with AI enhancement",
    description="""
    Generate multiple images with AI-enhanced prompts.
    
    **Features:**
    - Process up to 10 prompts per request
    - Each prompt goes through full AI enhancement pipeline
    - Sequential processing with 4s delay between requests
    - Partial success support
    
    **Example:**
    ```json
    {
      "prompts": [
        "A peaceful mountain landscape",
        "Một cô gái trong công viên",
        "Un chat mignon"
      ],
      "enhancement_config": {
        "enable_translation": true,
        "enable_enhancement": true
      }
    }
    ```
    """
)
async def generate_batch(request: BatchImageRequest):
    """Generate multiple images with AI enhancement"""
    try:
        logger.info(f"Generating batch of {len(request.prompts)} images with AI enhancement")
        result = await image_service.generate_batch(request)
        
        logger.info(
            f"Batch complete: {result.successful_images}/{result.total_images} successful "
            f"in {result.total_time:.2f}s"
        )
        
        return result
        
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.exception(f"Unexpected error in generate_batch: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/generate-direct",
    summary="Generate image directly with Leonardo (no AI enhancement)",
    description="""
    Generate image directly with Leonardo.ai without AI prompt enhancement.
    Returns the image file directly (PNG format).
    
    Supports Vietnamese and other Unicode characters.
    
    **Example:**
    ```json
    {
      "prompt": "Một cô gái đang đọc sách"
    }
    ```
    """
)
async def generate_direct(request: DirectFluxRequest):
    """Generate image directly with Leonardo (no AI enhancement) and return as PNG file"""
    try:
        logger.info(f"Generating image directly with Leonardo: {request.prompt[:100]}...")
        result = await leonardo_service.generate_image(request)
        
        if not result.success:
            raise HTTPException(
                status_code=500,
                detail={
                    "message": "Image generation failed",
                    "error": result.error,
                    "prompt": request.prompt
                }
            )
        
        # Decode base64 to bytes
        image_bytes = base64.b64decode(result.image_base64)
        
        # Return as streaming response (PNG file)
        # URL-encode prompt to handle Vietnamese/Unicode characters in headers
        return StreamingResponse(
            BytesIO(image_bytes),
            media_type="image/png",
            headers={
                "Content-Disposition": "attachment; filename=generated_image.png",
                "X-Generation-Time": str(result.generation_time),
                "X-Prompt": quote(request.prompt[:100]),
            }
        )
        
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.exception(f"Unexpected error in generate_direct: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/upload-and-generate",
    summary="Upload image file and generate (Image-to-Image)",
    description="""
    Upload an image file directly and transform it with AI.
    
    **Form fields:**
    - `file`: Image file (JPG, PNG, WebP)
    - `prompt`: Text description for transformation
    - `width`: Output width (default: 1200)
    - `height`: Output height (default: 1200)
    - `enable_ai_enhancement`: Enable AI prompt enhancement (default: true)
    
    **Example usage with cURL:**
    ```bash
    curl -X POST "http://localhost:8088/api/images/upload-and-generate" \\
      -F "file=@input.jpg" \\
      -F "prompt=Transform into professional product photo" \\
      -F "width=1200" \\
      -F "height=1200" \\
      --output output.png
    ```
    
    **Example with Python requests:**
    ```python
    files = {'file': open('input.jpg', 'rb')}
    data = {'prompt': 'Professional product photo', 'width': 1200, 'height': 1200}
    response = requests.post(url, files=files, data=data)
    ```
    """
)
async def upload_and_generate(
    file: UploadFile = File(..., description="Image file to transform"),
    prompt: str = Form(..., description="Transformation prompt"),
    width: int = Form(1200, description="Output width"),
    height: int = Form(1200, description="Output height"),
    enable_ai_enhancement: bool = Form(True, description="Enable AI prompt enhancement")
):
    """Upload image file and generate transformed image"""
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type: {file.content_type}. Must be an image (JPG, PNG, WebP)"
            )
        
        logger.info(f"Received file upload: {file.filename} ({file.content_type})")
        logger.info(f"Prompt: {prompt[:100]}...")
        
        # Read and encode image to base64
        image_bytes = await file.read()
        image_base64 = base64.b64encode(image_bytes).decode('utf-8')
        
        logger.info(f"Image encoded, size: {len(image_bytes)} bytes")
        
        # Create request
        from dto import LeonardoGenerationParams
        
        if enable_ai_enhancement:
            # Use AI enhancement
            request = ImageGenerationRequest(
                prompt=prompt,
                input_image=image_base64,
                parameters=LeonardoGenerationParams(width=width, height=height)
            )
            
            logger.info("Generating with AI enhancement...")
            result = await image_service.generate_with_enhancement(request)
            
            if not result.success:
                raise HTTPException(
                    status_code=500,
                    detail={
                        "message": "Image generation failed",
                        "error": result.error
                    }
                )
            
            # Return result
            output_bytes = base64.b64decode(result.image_base64)
            
            return StreamingResponse(
                BytesIO(output_bytes),
                media_type="image/png",
                headers={
                    "Content-Disposition": f"attachment; filename=transformed_{file.filename}",
                    "X-Generation-Time": str(result.generation_time),
                    "X-Total-Time": str(result.total_time),
                    "X-Original-Prompt": quote(prompt[:100]),
                    "X-Enhanced-Prompt": quote(result.enhanced_prompt_info.enhanced_prompt[:100]) if result.enhanced_prompt_info else "",
                }
            )
        else:
            # Direct generation (no AI enhancement)
            request = DirectFluxRequest(
                prompt=prompt,
                input_image=image_base64,
                parameters=LeonardoGenerationParams(width=width, height=height)
            )
            
            logger.info("Generating directly (no AI enhancement)...")
            result = await leonardo_service.generate_image(request)
            
            if not result.success:
                raise HTTPException(
                    status_code=500,
                    detail={
                        "message": "Image generation failed",
                        "error": result.error
                    }
                )
            
            # Return result
            output_bytes = base64.b64decode(result.image_base64)
            
            return StreamingResponse(
                BytesIO(output_bytes),
                media_type="image/png",
                headers={
                    "Content-Disposition": f"attachment; filename=transformed_{file.filename}",
                    "X-Generation-Time": str(result.generation_time),
                    "X-Prompt": quote(prompt[:100]),
                }
            )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Unexpected error in upload_and_generate: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/upload-product-marketing",
    summary="Upload product & gift images and create marketing banner",
    description="""
    Upload product image and gift image, then create professional marketing banner with fixed layout.
    AI will automatically generate brand logo from brand name.
    
    **Form fields:**
    - `product_image`: Product image file (REQUIRED, recommend: already removed background)
    - `gift_image`: Gift image file (optional, recommend: already removed background)
    - `brand_name`: Brand name (e.g., "X-Men") - AI will create logo from this
    - `product_name`: Product name (e.g., "Dầu Gội Đầu X-Men Fire")
    - `product_capacity`: Product capacity (e.g., "650ml")
    - `gift_description`: Gift description (e.g., "Bông tắm cao cấp")
    - `voucher_discount`: Voucher discount (e.g., "20%", "30%", "50%")
    - `theme`: Marketing theme (e.g., "Tết", "Valentine", "Christmas")
    
    **Example with cURL:**
    ```bash
    curl -X POST "http://localhost:8088/api/images/upload-product-marketing" \\
      -F "product_image=@xmen.jpg" \\
      -F "gift_image=@gift.jpg" \\
      -F "brand_name=X-Men" \\
      -F "product_name=Dầu Gội Đầu X-Men Fire" \\
      -F "product_capacity=650ml" \\
      -F "gift_description=Bông tắm cao cấp" \\
      -F "voucher_discount=30%" \\
      -F "theme=Christmas" \\
      --output banner.png
    ```
    
    **Example with Python:**
    ```python
    files = {
        'product_image': open('xmen.jpg', 'rb'),
        'gift_image': open('gift.jpg', 'rb')
    }
    data = {
        'brand_name': 'X-Men',
        'product_name': 'Dầu Gội Đầu X-Men Fire',
        'product_capacity': '650ml',
        'gift_description': 'Bông tắm cao cấp',
        'voucher_discount': '30%',
        'theme': 'Christmas'
    }
    response = requests.post(url, files=files, data=data)
    ```
    """
)
async def upload_product_marketing(
    product_image: UploadFile = File(..., description="Product image file"),
    gift_image: Optional[UploadFile] = File(None, description="Gift image file (optional)"),
    brand_name: str = Form(..., description="Brand name (AI will create logo)"),
    product_name: str = Form(..., description="Product name"),
    product_capacity: str = Form(..., description="Product capacity (e.g., '650ml')"),
    gift_description: str = Form(..., description="Gift description"),
    voucher_discount: str = Form("20%", description="Voucher discount (e.g., '20%', '30%', '50%')"),
    theme: str = Form("Tết", description="Marketing theme (Tết, Valentine, Christmas, etc.)")
):
    """Upload product & gift images and create marketing banner with AI-generated logo"""
    try:
        # Validate product image
        if not product_image.content_type or not product_image.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid product image type: {product_image.content_type}"
            )
        
        logger.info(f"Creating product marketing banner:")
        logger.info(f"  Brand: {brand_name} (AI will generate logo)")
        logger.info(f"  Product: {product_name}")
        logger.info(f"  Capacity: {product_capacity}")
        logger.info(f"  Gift: {gift_description}")
        logger.info(f"  Voucher: {voucher_discount}")
        logger.info(f"  Theme: {theme}")
        logger.info(f"  Product Image: {product_image.filename}")
        
        # Read and encode product image
        product_bytes = await product_image.read()
        product_base64 = base64.b64encode(product_bytes).decode('utf-8')
        logger.info(f"  Product image size: {len(product_bytes)} bytes")
        
        # Read and encode gift image if provided
        gift_base64 = None
        if gift_image:
            if not gift_image.content_type or not gift_image.content_type.startswith('image/'):
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid gift image type: {gift_image.content_type}"
                )
            gift_bytes = await gift_image.read()
            gift_base64 = base64.b64encode(gift_bytes).decode('utf-8')
            logger.info(f"  Gift Image: {gift_image.filename}")
            logger.info(f"  Gift image size: {len(gift_bytes)} bytes")
        else:
            logger.info(f"  No gift image provided, AI will generate")
        
        # Create request with product marketing
        from dto import ProductMarketingInput, LeonardoGenerationParams
        
        request = ImageGenerationRequest(
            prompt="Create professional product marketing banner with AI-generated brand logo",
            product_marketing=ProductMarketingInput(
                brand_name=brand_name,
                product_name=product_name,
                product_capacity=product_capacity,
                gift_description=gift_description,
                voucher_discount=voucher_discount,
                theme=theme,
                base_image=product_base64,
                gift_image=gift_base64
            ),
            parameters=LeonardoGenerationParams(width=1200, height=1200),
            enhancement_config=None  # Product marketing has its own prompt
        )
        
        logger.info("Generating marketing banner...")
        result = await image_service.generate_with_enhancement(request)
        
        if not result.success:
            raise HTTPException(
                status_code=500,
                detail={
                    "message": "Marketing banner generation failed",
                    "error": result.error
                }
            )
        
        # Return result
        output_bytes = base64.b64decode(result.image_base64)
        
        return StreamingResponse(
            BytesIO(output_bytes),
            media_type="image/png",
            headers={
                "Content-Disposition": f"attachment; filename=marketing_{quote(theme.lower())}_{voucher_discount.replace('%', 'pct')}_{product_image.filename}",
                "X-Generation-Time": str(result.generation_time),
                "X-Total-Time": str(result.total_time),
                "X-Theme": quote(theme),
                "X-Voucher": quote(voucher_discount),
                "X-Brand": quote(brand_name),
                "X-Product": quote(product_name),
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Unexpected error in upload_product_marketing: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/health",
    summary="Check service health",
    description="Verify service configuration and API key availability"
)
async def health_check():
    """Check service health"""
    try:
        from config import settings
        
        return {
            "status": "ok",
            "service": settings.service_name,
            "leonardo": {
                "model": settings.leonardo_model,
                "has_api_key": bool(settings.leonardo_api_key),
                "timeout": settings.leonardo_timeout,
                "max_retries": settings.leonardo_max_retries,
                "style_id": settings.leonardo_style_id or "default"
            },
            "ai_enhancement": {
                "enabled": settings.enable_prompt_enhancement,
                "default_provider": settings.default_llm_provider,
                "providers": {
                    "openai": bool(settings.openai_api_key),
                    "anthropic": bool(settings.anthropic_api_key),
                    "gemini": bool(settings.google_api_key)
                }
            }
        }
    except Exception as e:
        logger.exception(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
