from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str
    DEBUG: bool

    DATABASE_URL: str
    REDIS_URL: str

    GOOGLE_API_KEY: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    QDRANT_HOST: str
    QDRANT_PORT: int
    QDRANT_COLLECTION: str

    EMBEDDING_MODEL: str
    EMBEDDING_DIMENSIONS: int

    class Config:
        env_file = ".env"


settings = Settings()