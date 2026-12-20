
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):

    # Main business database
    DB_HOST: str
    DB_PORT: int = 3306
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    # Query history database
    HISTORY_DB_HOST: str = "localhost"
    HISTORY_DB_PORT: int = 3306
    HISTORY_DB_USER: str
    HISTORY_DB_PASSWORD: str

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        extra="ignore"
    )


settings = Settings()
