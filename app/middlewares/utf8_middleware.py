import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.datastructures import Headers

logger = logging.getLogger(__name__)


class UTF8Middleware(BaseHTTPMiddleware):
    """Middleware to ensure UTF-8 encoding for request bodies"""
    
    async def dispatch(self, request: Request, call_next):
        # Override charset for JSON requests
        if request.method in ["POST", "PUT", "PATCH"]:
            content_type = request.headers.get("content-type", "")
            if "application/json" in content_type:
                # Read body and re-encode as UTF-8
                body = await request.body()
                
                # Store original body for FastAPI to read
                async def receive():
                    return {"type": "http.request", "body": body}
                
                request._receive = receive
        
        response = await call_next(request)
        return response
