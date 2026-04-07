from fastapi import Header, HTTPException, status
from .config import settings

async def verify_api_key(x_api_key: str = Header(None)):
    """
    Validates the API Key from headers. 
    Matches the 'Security' and 'Authentication' requirements.
    """
    # This checks against the SECRET_KEY in your .env file
    if not x_api_key or x_api_key != settings.SECRET_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key. Access denied.",
            headers={"WWW-Authenticate": "ApiKey"},
        )
    return x_api_key