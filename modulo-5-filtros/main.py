"""Módulo 5: búsquedas, filtros, orden y paginación.

Este archivo es la API del módulo 4 terminada. Si terminaste la tuya, puedes
seguir trabajando en tu propio main.py.

1. Carga 200 libros de ejemplo:  python seed.py
2. Completa los TODO de listar_libros
3. Ejecuta:  fastapi dev main.py  ->  http://localhost:8000/docs
   Prueba:   /libros?autor=rulfo   /libros?disponible=true   /libros?pagina=2
"""
from bson import ObjectId
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pymongo import AsyncMongoClient

app = FastAPI(title="Biblioteca")

# Conexión a MongoDB (cámbiala si usas Atlas)
client = AsyncMongoClient("mongodb://localhost:27017")
db = client["biblioteca"]


class Libro(BaseModel):
    titulo: str
    autor: str
    anio: int
    disponible: bool = True


def a_json(doc: dict) -> dict:
    """Convierte el _id (ObjectId) en texto para poder responder en JSON."""
    doc["id"] = str(doc.pop("_id"))
    return doc


def validar_id(id: str) -> ObjectId:
    """Convierte el id de texto a ObjectId; responde 400 si no es válido."""
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Id inválido")
    return ObjectId(id)


@app.get("/")
def inicio():
    return {"mensaje": "API de la Biblioteca. Ve a /docs"}


# CREATE: insert_one -> 201
@app.post("/libros", status_code=201)
async def crear_libro(libro: Libro):
    resultado = await db.libros.insert_one(libro.model_dump())
    return {"id": str(resultado.inserted_id), **libro.model_dump()}


# READ (todos) con filtros y paginación
@app.get("/libros")
async def listar_libros():
    # TODO 1: agrega parámetros de consulta (query) a la función:
    #   autor: str | None = None
    #   disponible: bool | None = None
    #   pagina: int = 1
    #   por_pagina: int = 10

    # TODO 2: arma el filtro, empezando con un diccionario vacío: filtro = {}
    #   - si llega autor, que el autor CONTENGA ese texto sin importar mayúsculas
    #     Pista: {"$regex": autor, "$options": "i"}
    #   - si disponible no es None, filtra por ese valor

    # TODO 3: calcula cuántos libros saltar: (pagina - 1) * por_pagina

    # TODO 4: cambia esta consulta para que use el filtro, ordene por título
    #   de la A a la Z y pagine:  .find(filtro).sort(...).skip(...).limit(...)
    libros = await db.libros.find().to_list(100)
    return [a_json(l) for l in libros]


# READ (uno): find_one -> 200 o 404
@app.get("/libros/{id}")
async def obtener_libro(id: str):
    libro = await db.libros.find_one({"_id": validar_id(id)})
    if libro is None:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return a_json(libro)


# UPDATE: update_one -> 200 o 404
@app.put("/libros/{id}")
async def actualizar_libro(id: str, libro: Libro):
    resultado = await db.libros.update_one(
        {"_id": validar_id(id)}, {"$set": libro.model_dump()}
    )
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return {"id": id, **libro.model_dump()}


# DELETE: delete_one -> 204 o 404
@app.delete("/libros/{id}", status_code=204)
async def borrar_libro(id: str):
    resultado = await db.libros.delete_one({"_id": validar_id(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
