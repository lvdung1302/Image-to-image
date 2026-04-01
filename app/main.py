import logging
from fastapi import FastAPI, HTTPException, Security, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import APIKeyHeader

from config import settings
from app.controllers.images import router as images_router
from app.middlewares.logging_middleware import LoggingMiddleware

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="FLUX Image Agent",
    description="AI-powered image generation service with intelligent prompt enhancement and FLUX model",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Logging middleware
app.add_middleware(LoggingMiddleware)

# API Key authentication (optional)
_api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verify_api_key(api_key: str = Security(_api_key_header)):
    """Verify API key if configured"""
    if not settings.service_api_key:
        return  # No key configured = auth disabled
    if api_key != settings.service_api_key:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


# Include routers
app.include_router(
    images_router,
    prefix="/api/images",
    tags=["Image Generation"],
    dependencies=[Depends(verify_api_key)]
)


@app.get("/", tags=["System"])
def root():
    """Root endpoint"""
    return {
        "service": settings.service_name,
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health", tags=["System"])
def health():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": settings.service_name
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.service_port,
        reload=True
    )
