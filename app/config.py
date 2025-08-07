from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://ulrich:torvplck@localhost/capstone_db"
    SECRET_KEY: str = "1537509261127a9b29330063c317828961bf5ac21d166568b6a1d9f0ab0b8726"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()