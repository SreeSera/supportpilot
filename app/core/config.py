from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "SupportPilot"
    environment: str = "local"
    log_level: str = "INFO"
    database_url: str = "postgresql+asyncpg://localhost:5432/supportpilot"
    test_database_url: str | None = None

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
