"""
Authentication and authorization middleware
"""
import logging
from fastapi import HTTPException, status
from fastapi.security import HTTPAuthCredentials
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


async def verify_api_key(api_key: str) -> bool:
    """
    Verify API key
    """
    expected_key = settings.API_KEY
    
    if not api_key or api_key != expected_key:
        logger.warning(f"Invalid API key attempt")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key"
        )
    
    return True
