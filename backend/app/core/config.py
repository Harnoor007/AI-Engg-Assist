from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str
    DEBUG: bool

    DATABASE_URL: str
    REDIS_URL: str

    GOOGLE_API_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()
