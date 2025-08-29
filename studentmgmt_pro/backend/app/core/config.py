
from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl
from typing import List, Union

class Settings(BaseSettings):
    APP_NAME: str = "Student Management API"
    APP_VERSION: str = "1.0.0"
    SECRET_KEY: str = "change_this_secret_key"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 240
    DATABASE_URL: str = "sqlite:///./app.db"
    CORS_ORIGINS: List[Union[AnyHttpUrl, str]] = ["*"]

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
