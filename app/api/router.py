from fastapi import APIRouter, Depends, Path, HTTPException
from app.api.deps import limiter
from app.core.security import validate_api_key
from app.services.search_service import SearchService
from app.services.gemini_service import AIService
from fastapi import Request

router = APIRouter()

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_market_sector(
    request: Request,
    sector: str = Path(..., example="pharmaceuticals"),
    api_key: str = Depends(validate_api_key)
):
    """
    Core Workflow:
    1. Validate Sector Input
    2. Collect Market News (Scraping/Search)
    3. Analyze with Gemini AI
    4. Return Structured Markdown
    """
    try:
        
        raw_market_data = await SearchService.fetch_current_news(sector)
        
      
        markdown_report = await AIService.process_analysis(sector, raw_market_data)
        
        
        return {
            "sector": sector,
            "report": markdown_report,
            "metadata": {
                "engine": "Google Gemini Pro",
                "region": "India",
                "format": "markdown"
            }
        }
    except Exception as e:
        
        raise HTTPException(
            status_code=503, 
            detail=f"Analysis Engine Error: {str(e)}"
        )