from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Hair Consulting AI"
    OPENAI_API_KEY: Optional[str] = None
    GEMINI_API_KEY: Optional[str] = None
    STORAGE_DIR: str = "storage"
    GEMINI_MODEL_ID: str = "gemini-2.5-flash-image-preview"

    class Config:
        env_file = "app/.env"
        extra = "ignore"

settings = Settings()
