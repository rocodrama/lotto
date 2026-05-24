from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Lotto Auto"
    database_url: str = "sqlite:///./data/lotto.db"
    secret_key: str = "change-me"
    fernet_key: str = ""
    discord_bot_token: str = ""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
