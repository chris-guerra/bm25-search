import os
from typing import Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:postgres@localhost:5432/bm25_search"
    opensearch_url: str = "http://localhost:9200"
    opensearch_username: Optional[str] = None
    opensearch_password: Optional[str] = None
    
    class Config:
        env_file = ".env"


settings = Settings()
