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
        # TODO 1: solo la PRIMERA vez (si cls._instancia es None):
        #   - crea la instancia:      cls._instancia = super().__new__(cls)
        #   - guárdale el cliente:    cls._instancia.client = AsyncMongoClient(settings.mongo_uri)
        #   - y la base de datos:     cls._instancia.db = cls._instancia.client[settings.db_name]

        # TODO 2: devuelve siempre la misma instancia: return cls._instancia
        ...

    async def cerrar(self):
        await self.client.close()
        Database._instancia = None


def get_db():
    """Dependencia de FastAPI: entrega la base de datos a cada endpoint."""
    # TODO 3: devuelve la base de datos del singleton: Database().db
    ...
