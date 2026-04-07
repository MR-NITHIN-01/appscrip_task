from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "Appscrip Trade Opportunities API"
    
    
    GEMINI_API_KEY: str = "AIzaSyAF_QTx9rD_qSNOK1WTqkPwnPDCOCqbZBI"
    APP_SECRET_KEY: str = "Appscrip_Advanced_Secure_2026" 
    
    @property
    def SECRET_KEY(self) -> str:
        return self.APP_SECRET_KEY

    ALLOWED_SECTORS: List[str] = ["pharmaceuticals", "technology", "agriculture", "finance"]

    class Config:
        
        env_file = ".env"
        extra = "ignore"

settings = Settings()