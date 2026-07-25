"""Application configuration via pydantic-settings + .env file."""

from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    BASE_URL: str = "https://www.saucedemo.com"
    HEADLESS: bool = False
    BROWSER: Literal["chromium", "firefox", "webkit"] = "chromium"
    SLOW_MO: int = 0
    DEFAULT_TIMEOUT: int = 30_000
    VIEWPORT_WIDTH: int = 1280
    VIEWPORT_HEIGHT: int = 720
    RETRY_TIMES: int = 0
    LOG_LEVEL: str = "INFO"
    STANDARD_USERNAME: str = "standard_user"
    STANDARD_PASSWORD: str = "secret_sauce"

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent / ".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
