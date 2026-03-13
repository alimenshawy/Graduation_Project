from pydantic_settings import BaseSettings, SettingsConfigDict  # Settings management using Pydantic

class Settings(BaseSettings):
    PROJECT_NAME: str = "Nile River Navigation API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    
    DATABASE_URL: str
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
