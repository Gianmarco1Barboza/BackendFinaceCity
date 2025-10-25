from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Lee .env y acepta MAYÚSCULAS/minúsculas; ignora claves extra
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False, extra="ignore")

    app_name: str = "RiskSim"
    env: str = "dev"
    debug: bool = True

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/risksim"

    jwt_secret: str = "CHANGE_ME"
    jwt_alg: str = "HS256"
    access_token_expire_minutes: int = 60

settings = Settings()
