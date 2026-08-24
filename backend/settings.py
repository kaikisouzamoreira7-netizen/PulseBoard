from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://pulseboard:pulseboard@db:5432/pulseboard"
    cors_origins: str = "http://localhost:5173"
    github_token: str | None = None
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
