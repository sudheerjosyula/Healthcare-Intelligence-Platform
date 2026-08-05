"""
Application settings for the Healthcare Intelligence Platform (HIP).

This module centralizes all environment-specific configuration
used throughout the application.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application Settings
    """

    app_name: str = "Healthcare Intelligence Platform"
    app_version: str = "1.0.0"
    app_env: str = "development"
    app_debug: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()