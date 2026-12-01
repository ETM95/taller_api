"""Comprueba que Python, FastAPI, PyMongo y MongoDB están listos para el taller.

Uso: python verificar.py
"""
import asyncio
import sys

import fastapi
import pymongo
from pymongo import AsyncMongoClient

MONGO_URI = "mongodb://localhost:27017"  # cámbiala si usas Atlas


async def main():
    print("Python ", sys.version.split()[0])
    print("FastAPI", fastapi.__version__)
    print("PyMongo", pymongo.version)

    client = AsyncMongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    info = await client.server_info()
    print("MongoDB", info["version"])

    col = client["verificacion"]["prueba"]
    await col.insert_one({"ok": True})
    assert await col.find_one({"ok": True}) is not None
    await client.drop_database("verificacion")
    await client.close()
    print("TODO LISTO")


asyncio.run(main())
