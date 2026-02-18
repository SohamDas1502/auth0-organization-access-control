import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    OIDC_AUTHORITY: str = os.getenv("OIDC_AUTHORITY", "")
    OIDC_AUDIENCE: str = os.getenv("OIDC_AUDIENCE", "")
    OIDC_CLIENT_ID: str = os.getenv("OIDC_CLIENT_ID", "")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    CORS_ORIGINS: str = os.getenv("CORS_ORIGINS", "http://localhost:3000")

    class Config:
        case_sensitive = True


settings = Settings()
