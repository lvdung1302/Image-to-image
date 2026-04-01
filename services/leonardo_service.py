import logging
import time
import base64
import requests
import json
from typing import Optional
from io import BytesIO

from config import settings
from dto import DirectFluxRequest, DirectFluxResponse

logger = logging.getLogger(__name__)


class LeonardoService:
    """
    Leonardo.ai API client for image generation
    
    Supports:
    - Text-to-image generation
    - Image-to-image generation with reference images
    - Nano Banana 2 model
    """
    
    def __init__(self):
        self.api_key = settings.leonardo_api_key
        self.model = settings.leonardo_model
        self.timeout = settings.leonardo_timeout
        self.max_retries = settings.leonardo_max_retries
        self.retry_delay = settings.leonardo_retry_delay
        self.style_id = settings.leonardo_style_id
        
        if not self.api_key:
            logger.warning("Leonardo API key not configured")
        
        self.headers = {
            "accept": "application/json",
            "authorization": f"Bearer {self.api_key}",
            "content-type": "application/json"
        }
        
        logger.info(f"LeonardoService initialized with model: {self.model}")
    
    async def upload_image(self, image_base64: str) -> Optional[str]:
        """
        Upload image to Leonardo.ai cloud storage
        
        Args:
            image_base64: Base64 encoded image
            
        Returns:
            Upload ID if successful, None otherwise
        """
        try:
            # Step 1: Initialize upload
            upload_url = "https://cloud.leonardo.ai/api/rest/v1/init-image"
            upload_res = requests.post(
                upload_url,
                headers=self.headers,
                json={"extension": "jpg"},
                timeout=30
            )
            
            if upload_res.status_code != 200:
                logger.error(f"Upload init failed: {upload_res.text}")
                return None
            
            upload_data = upload_res.json()["uploadInitImage"]
            upload_id = upload_data["id"]
            upload_target_url = upload_data["url"]
            upload_fields = upload_data.get("fields", {})
            
            logger.info(f"Upload initialized with ID: {upload_id}")
            
            # Step 2: Upload to S3
            image_bytes = base64.b64decode(image_base64)
            
            if isinstance(upload_fields, str):
                upload_fields = json.loads(upload_fields)
            
            files = {"file": ("input.jpg", BytesIO(image_bytes), "image/jpeg")}
            s3_res = requests.post(
                upload_target_url,
                data=upload_fields,
                files=files,
                timeout=60
            )
            
            if s3_res.status_code != 204:
                logger.error(f"S3 upload failed. Status: {s3_res.status_code}, Response: {s3_res.text}")
                return None
            
            logger.info(f"Image uploaded successfully with ID: {upload_id}")
            return upload_id
            
        except Exception as e:
            logger.exception(f"Image upload failed: {e}")
            return None
    
    async def generate_image(self, request: DirectFluxRequest) -> DirectFluxResponse:
        """
        Generate image using Leonardo.ai API
        
        Args:
            request: Image generation request
            
        Returns:
            DirectFluxResponse with generated image or error
        """
        start_time = time.time()
        
        try:
            if not self.api_key:
                return DirectFluxResponse(
                    success=False,
                    prompt=request.prompt,
                    error="Leonardo API key not configured",
                    generation_time=0
                )
            
            # Handle image upload if input_image is provided
            upload_id = None
            if request.input_image:
                logger.info("Uploading reference image...")
                upload_id = await self.upload_image(request.input_image)
                if not upload_id:
                    return DirectFluxResponse(
                        success=False,
                        prompt=request.prompt,
                        error="Failed to upload reference image",
                        generation_time=time.time() - start_time
                    )
            
            # Handle multiple images if provided (for product marketing)
            gift_upload_id = None
            if hasattr(request, 'gift_image') and request.gift_image:
                logger.info("Uploading gift image...")
                gift_upload_id = await self.upload_image(request.gift_image)
                if not gift_upload_id:
                    logger.warning("Failed to upload gift image, continuing with product image only")
            
            # Build generation payload
            params = request.parameters
            width = params.width if params else 1200
            height = params.height if params else 1200
            
            payload = {
                "model": self.model,
                "parameters": {
                    "width": width,
                    "height": height,
                    "prompt": request.prompt,
                    "quantity": 1,
                    "prompt_enhance": "OFF"
                },
                "public": False
            }
            
            # Add image references if available
            if upload_id or gift_upload_id:
                image_references = []
                
                # Add product image (primary reference, HIGH strength to preserve exactly)
                # Note: Leonardo API strength values are: LOW, MID, HIGH, ULTRA_HIGH
                if upload_id:
                    image_references.append({
                        "image": {
                            "id": upload_id,
                            "type": "UPLOADED"
                        },
                        "strength": "HIGH"  # HIGH strength to preserve product exactly as uploaded, no modifications
                    })
                
                # Add gift image (secondary reference, HIGH strength to preserve exact colors)
                if gift_upload_id:
                    image_references.append({
                        "image": {
                            "id": gift_upload_id,
                            "type": "UPLOADED"
                        },
                        "strength": "HIGH"  # HIGH strength to preserve gift colors exactly (black stays black, pink stays pink)
                    })
                
                payload["parameters"]["guidances"] = {
                    "image_reference": image_references
                }
                
                logger.info(f"Using {len(image_references)} image reference(s) for generation")
                logger.info(f"Payload: {json.dumps(payload, indent=2)}")
            
            # Add style if configured
            if self.style_id:
                payload["parameters"]["style_ids"] = [self.style_id]
            
            # Generate image with retry logic
            for attempt in range(self.max_retries):
                try:
                    logger.info(f"Generating image (attempt {attempt + 1}/{self.max_retries})...")
                    
                    # Step 1: Start generation
                    gen_url = "https://cloud.leonardo.ai/api/rest/v2/generations"
                    gen_res = requests.post(
                        gen_url,
                        headers=self.headers,
                        json=payload,
                        timeout=30
                    )
                    
                    if gen_res.status_code != 200:
                        logger.error(f"Generation failed: {gen_res.text}")
                        if attempt < self.max_retries - 1:
                            time.sleep(self.retry_delay)
                            continue
                        return DirectFluxResponse(
                            success=False,
                            prompt=request.prompt,
                            error=f"Generation API error: {gen_res.text}",
                            generation_time=time.time() - start_time
                        )
                    
                    result = gen_res.json()
                    logger.info(f"Generation API raw response type: {type(result)}")
                    logger.info(f"Generation API response: {json.dumps(result, indent=2) if isinstance(result, (dict, list)) else str(result)}")
                    
                    # Handle different response formats
                    generation_id = None
                    
                    if isinstance(result, list):
                        # v2 API returns a list of generation objects
                        if len(result) > 0 and isinstance(result[0], dict):
                            logger.info(f"Response is list, first item keys: {list(result[0].keys())}")
                            # Try common field names
                            if "generationId" in result[0]:
                                generation_id = result[0]["generationId"]
                            elif "id" in result[0]:
                                generation_id = result[0]["id"]
                            elif "generation_id" in result[0]:
                                generation_id = result[0]["generation_id"]
                    elif isinstance(result, dict):
                        logger.info(f"Response is dict, top-level keys: {list(result.keys())}")
                        # v1 API or different v2 format
                        if "generate" in result:
                            generation_id = result["generate"]["generationId"]
                        elif "sdGenerationJob" in result:
                            generation_id = result["sdGenerationJob"]["generationId"]
                        elif "generationId" in result:
                            generation_id = result["generationId"]
                        elif "id" in result:
                            generation_id = result["id"]
                        # Check for nested data structures
                        elif "data" in result:
                            data = result["data"]
                            if isinstance(data, dict):
                                if "generationId" in data:
                                    generation_id = data["generationId"]
                                elif "id" in data:
                                    generation_id = data["id"]
                        # Check for generations array
                        elif "generations" in result:
                            gens = result["generations"]
                            if isinstance(gens, list) and len(gens) > 0:
                                if "generationId" in gens[0]:
                                    generation_id = gens[0]["generationId"]
                                elif "id" in gens[0]:
                                    generation_id = gens[0]["id"]
                    
                    if not generation_id:
                        logger.error(f"Could not extract generation ID from response structure")
                        logger.error(f"Full response: {json.dumps(result, indent=2) if isinstance(result, (dict, list)) else str(result)}")
                        return DirectFluxResponse(
                            success=False,
                            prompt=request.prompt,
                            error=f"Could not extract generation ID from API response. Check logs for details.",
                            generation_time=time.time() - start_time
                        )
                    
                    logger.info(f"Generation started with ID: {generation_id}")
                    
                    # Step 2: Poll for result
                    poll_url = f"https://cloud.leonardo.ai/api/rest/v1/generations/{generation_id}"
                    max_poll_time = self.timeout
                    poll_start = time.time()
                    
                    while time.time() - poll_start < max_poll_time:
                        time.sleep(5)  # Wait 5 seconds between polls
                        
                        poll_res = requests.get(poll_url, headers=self.headers, timeout=30)
                        data = poll_res.json()
                        
                        generation = data.get("generations_by_pk", {})
                        status = generation.get("status", "PENDING")
                        logger.info(f"Generation status: {status}")
                        
                        if status == "COMPLETE":
                            images = generation.get("generated_images", [])
                            if not images:
                                return DirectFluxResponse(
                                    success=False,
                                    prompt=request.prompt,
                                    error="No images returned from Leonardo",
                                    generation_time=time.time() - start_time
                                )
                            
                            # Download image
                            image_url = images[0]["url"]
                            logger.info(f"Downloading image from: {image_url}")
                            
                            img_res = requests.get(image_url, timeout=60)
                            if img_res.status_code != 200:
                                return DirectFluxResponse(
                                    success=False,
                                    prompt=request.prompt,
                                    error=f"Failed to download image: {img_res.status_code}",
                                    generation_time=time.time() - start_time
                                )
                            
                            # Convert to base64
                            image_base64 = base64.b64encode(img_res.content).decode('utf-8')
                            generation_time = time.time() - start_time
                            
                            logger.info(f"Image generated successfully in {generation_time:.2f}s")
                            
                            return DirectFluxResponse(
                                success=True,
                                image_base64=image_base64,
                                prompt=request.prompt,
                                generation_time=generation_time
                            )
                        
                        elif status == "FAILED":
                            logger.error(f"Generation failed: {json.dumps(generation, indent=2)}")
                            return DirectFluxResponse(
                                success=False,
                                prompt=request.prompt,
                                error="Leonardo generation failed",
                                generation_time=time.time() - start_time
                            )
                    
                    # Timeout
                    logger.warning(f"Generation timeout after {max_poll_time}s")
                    if attempt < self.max_retries - 1:
                        time.sleep(self.retry_delay)
                        continue
                    
                    return DirectFluxResponse(
                        success=False,
                        prompt=request.prompt,
                        error=f"Generation timeout after {max_poll_time}s",
                        generation_time=time.time() - start_time
                    )
                    
                except requests.exceptions.Timeout:
                    logger.warning(f"Request timeout (attempt {attempt + 1}/{self.max_retries})")
                    if attempt < self.max_retries - 1:
                        time.sleep(self.retry_delay)
                        continue
                    return DirectFluxResponse(
                        success=False,
                        prompt=request.prompt,
                        error="Request timeout",
                        generation_time=time.time() - start_time
                    )
                
                except Exception as e:
                    logger.exception(f"Generation attempt {attempt + 1} failed: {e}")
                    if attempt < self.max_retries - 1:
                        time.sleep(self.retry_delay)
                        continue
                    return DirectFluxResponse(
                        success=False,
                        prompt=request.prompt,
                        error=str(e),
                        generation_time=time.time() - start_time
                    )
            
            # Should not reach here
            return DirectFluxResponse(
                success=False,
                prompt=request.prompt,
                error="Max retries exceeded",
                generation_time=time.time() - start_time
            )
            
        except Exception as e:
            logger.exception(f"Leonardo image generation failed: {e}")
            return DirectFluxResponse(
                success=False,
                prompt=request.prompt,
                error=str(e),
                generation_time=time.time() - start_time
            )


# Singleton instance
leonardo_service = LeonardoService()
