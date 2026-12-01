"""Conexión a MongoDB con el patrón Singleton.

Singleton = una clase que solo puede tener UNA instancia.
Abrir una conexión es costoso; con el singleton toda la API comparte
la misma conexión sin importar cuántas veces se pida.
"""
from pymongo import AsyncMongoClient

from config import settings


class Database:
    _instancia = None  # aquí se guarda la única instancia

    def __new__(cls):
        # La primera vez se crea la conexión; las siguientes se reutiliza
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.client = AsyncMongoClient(settings.mongo_uri)
            cls._instancia.db = cls._instancia.client[settings.db_name]
        return cls._instancia

    async def cerrar(self):
        await self.client.close()
        Database._instancia = None


def get_db():
    """Dependencia de FastAPI: entrega la base de datos a cada endpoint."""
    return Database().db
