from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration settings."""
    
    app_name: str = "Address Book API"
    database_url: str = "sqlite+aiosqlite:///./addressbook.db"
    
    # CORS settings
    cors_origins: list[str] = ["*"]
    cors_credentials: bool = True
    cors_methods: list[str] = ["*"]
    cors_headers: list[str] = ["*"]
    
    class Config:
        env_file = ".env"


settings = Settings()
