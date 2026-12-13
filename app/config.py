"""Application configuration loaded from environment variables and .env file."""

from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Typed application settings."""

    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.8-flash"
    database_path: str = str(BASE_DIR / "data" / "mariner_prep.db")
    daily_api_limit: int = 250
    host: str = "127.0.0.1"
    port: int = 8000

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def resolved_db_path(self) -> Path:
        path = Path(self.database_path)
        if not path.is_absolute():
            path = BASE_DIR / path
        return path

    @property
    def has_valid_api_key(self) -> bool:
        key = (self.gemini_api_key or "").strip()
        return bool(key) and key != "your_google_ai_studio_api_key_here"


@lru_cache
def get_settings() -> Settings:
    return Settings()
