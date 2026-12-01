"""Configuración leída desde el archivo .env (nunca se sube a Git).

Antes: copia .env.example como .env
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # TODO 1: declara los campos con su valor por defecto:
    #   mongo_uri: str = "mongodb://localhost:27017"
    #   db_name: str = "biblioteca"
    #   (pydantic-settings busca MONGO_URI y DB_NAME en el archivo .env)

    # TODO 2: indica de qué archivo leer:
    #   model_config = SettingsConfigDict(env_file=".env")
    pass


settings = Settings()
