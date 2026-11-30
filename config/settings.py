"""Centralized, validated environment settings."""
from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    base_url: str = Field("https://opensource-demo.orangehrmlive.com", alias="ORANGEHRM_BASE_URL")
    username: str = Field("", alias="ORANGEHRM_USERNAME")
    password: str = Field("", alias="ORANGEHRM_PASSWORD")
    browser: str = Field("chromium", alias="BROWSER")
    headless: bool = Field(True, alias="HEADLESS")
    slow_mo: int = Field(0, ge=0, alias="SLOW_MO")
    default_timeout_ms: int = Field(10_000, gt=0, alias="DEFAULT_TIMEOUT_MS")
    navigation_timeout_ms: int = Field(30_000, gt=0, alias="NAVIGATION_TIMEOUT_MS")

    @property
    def has_credentials(self) -> bool:
        return bool(self.username.strip() and self.password)


@lru_cache
def get_settings() -> Settings:
    return Settings()
