"""Configuración leída desde el archivo .env (nunca se sube a Git)."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    mongo_uri: str = "mongodb://localhost:27017"
    db_name: str = "biblioteca"

    # JWT: el secreto firma los tokens. En producción usa uno largo y aleatorio:
    #   python -c "import secrets; print(secrets.token_hex(32))"
    jwt_secreto: str = "cambia-este-secreto-en-el-archivo-env"
    jwt_algoritmo: str = "HS256"
    jwt_minutos: int = 30

    # CORS: páginas web que pueden llamar a la API desde el navegador
    cors_origenes: list[str] = ["http://localhost:3000", "http://localhost:5173"]

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
