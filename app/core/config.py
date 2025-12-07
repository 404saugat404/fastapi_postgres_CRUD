from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:heheboii420@localhost:5432/my_db"

    class Config:
        env_file = ".env"

settings = Settings()