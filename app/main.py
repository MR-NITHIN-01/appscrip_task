from fastapi import FastAPI, Depends, Path, HTTPException, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from contextlib import asynccontextmanager


from .core.config import settings
from .core.exceptions import global_exception_handler
from .core.security import verify_api_key 
from .services.data_fetcher import MarketDataService
from .core.security import verify_api_key
from .services.ai_engine import GeminiAnalyzer


limiter = Limiter(key_func=get_remote_address)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handles startup events for AI models."""
    
    app.state.analyzer = GeminiAnalyzer()
    yield

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan,
    description="Advanced Trade Opportunities API with Gemini AI Analysis"
)


app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_exception_handler(Exception, global_exception_handler)


@app.get("/analyze/{sector}")
@limiter.limit("5/minute") 
async def get_market_analysis(
    request: Request,
    sector: str = Path(..., description="The sector to analyze (e.g., technology, pharmaceuticals)"),
    
    api_key: str = Depends(verify_api_key) 
):
    """
    Returns a structured markdown market analysis report[cite: 8, 31, 32, 53, 60].
    """
    
    normalized_sector = sector.lower().strip()
    if normalized_sector not in settings.ALLOWED_SECTORS:
        raise HTTPException(
            status_code=400, 
            detail=f"Unsupported sector. Use: {', '.join(settings.ALLOWED_SECTORS)}"
        )

    
    context = await MarketDataService.get_sector_context(normalized_sector)

    
    report = await app.state.analyzer.generate_markdown_report(normalized_sector, context)

    
    return {
        "status": "success",
        "sector": normalized_sector,
        "payload": report,
        "format": "markdown"
    }

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)