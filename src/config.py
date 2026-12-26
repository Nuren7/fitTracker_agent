from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # App name
    APP_NAME: str = "fitTracker_agent"

    # Database settings
    DATABASE_URL: str = "sqlite:///./fitTracker_agent.db"

    # Groq settings
    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-120b"
    
