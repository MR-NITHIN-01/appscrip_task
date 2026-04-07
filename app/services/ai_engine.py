import google.generativeai as genai
from ..core.config import settings

class GeminiAnalyzer:
    def __init__(self):
       
        api_key = settings.GEMINI_API_KEY
        
        if not api_key:
            print("CRITICAL: GEMINI_API_KEY is missing in ai_engine.py!")
        

        genai.configure(api_key=api_key)
        
       
        self.model = genai.GenerativeModel('gemini-3-flash-preview')

    async def generate_markdown_report(self, sector: str, context: str) -> str:
        """
        Generates a professional market report using Gemini 3 Flash.
        """
        prompt = f"""
        Act as a Senior Market Strategist. Analyze the {sector} sector in India using this data: {context}.
        
        Requirements for the Report:
        1. Use Professional Markdown formatting.
        2. Include a 'Trade Opportunity Score' (1-10).
        3. Identify 3 specific entry points for investors.
        4. Provide a 'Risk Matrix' table.
        5. Conclude with an 'Actionable Summary'.
        """
        try:
            
            response = await self.model.generate_content_async(prompt)
            return response.text
        except Exception as e:
            
            return f"AI Generation Error: {str(e)}. Please check if your API Key is active in Google AI Studio."