"""
Mirrorwebs Web API — Application Configuration.
"""

from typing import List
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from .env file."""

    # Application
    app_name: str = "Mirrorwebs Web API"
    app_version: str = "1.0.0"
    debug: bool = True

    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    timezone: str = "Asia/Kolkata"

    # Database (MySQL)
    database_url: str = "mysql+pymysql://root:admin1123@127.0.0.1/mirrorwebs"

    # SMTP Configuration for Company Email notifications
    smtp_server: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = "mirrorwebs@gmail.com"
    smtp_to: str = "mirrorwebs@gmail.com"

    # CORS
    cors_origins: str = "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173"

    @property
    def cors_origins_list(self) -> List[str]:
        """Parse comma-separated CORS origins into a list."""
        return [origin.strip() for origin in self.cors_origins.split(",")]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"


@lru_cache()
def get_settings() -> Settings:
    """Get cached application settings instance."""
    return Settings()
