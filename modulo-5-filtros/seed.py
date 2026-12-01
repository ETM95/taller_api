"""Borra la colección libros y carga 200 libros de ejemplo.

Uso: python seed.py
"""
import asyncio
import random

from pymongo import AsyncMongoClient

MONGO_URI = "mongodb://localhost:27017"  # cámbiala si usas Atlas
AUTORES = [
    "Juan Rulfo",
    "Rosario Castellanos",
    "Octavio Paz",
    "Elena Poniatowska",
    "Carlos Fuentes",
]


async def main():
    client = AsyncMongoClient(MONGO_URI)
    col = client["biblioteca"].libros
    await col.delete_many({})
    await col.insert_many(
        [
            {
                "titulo": f"Libro {i:03d}",
                "autor": random.choice(AUTORES),
                "anio": random.randint(1950, 2025),
                "disponible": random.random() > 0.3,
            }
            for i in range(1, 201)
        ]
    )
    print("Libros cargados:", await col.count_documents({}))
    await client.close()


asyncio.run(main())
