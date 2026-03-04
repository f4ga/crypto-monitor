from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    REDIS_URL: str = "redis://localhost:6379"
    CURRENT_PRICES_KEY: str = "current_prices"
    PRICE_STREAM_KEY: str = "price_history"
    MAX_STREAM_LEN: int = 100
    PRICE_UPDATE_INTERVAL: int = 10  # секунд

    class Config:
        env_file = ".env"

settings = Settings()
