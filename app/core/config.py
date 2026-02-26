from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:@localhost:5432/fitness_tracker"
    JWT_SECRET: str = "your-strong-secret-key"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 30
    MULTICARD_APP_ID: str = ""
    MULTICARD_SECRET: str = ""
    MULTICARD_TEST_MODE: bool = True


    class Config:
        env_file=".env"

settings = Settings()