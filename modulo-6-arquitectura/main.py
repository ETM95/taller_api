"""Módulo 6: arquitectura de la API.

Orden sugerido: config.py → database.py → models.py → routers/libros.py → main.py

Antes de ejecutar: copia .env.example como .env
Ejecutar: fastapi dev main.py
  Swagger UI -> http://localhost:8000/docs
  ReDoc      -> http://localhost:8000/redoc
  OpenAPI    -> http://localhost:8000/openapi.json
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Database
from routers import libros


@asynccontextmanager
async def lifespan(app: FastAPI):
    # TODO 1: al ARRANCAR (antes del yield):
    #   - crea la conexión con el singleton:  db = Database()
    #   - comprueba que MongoDB responde:     await db.client.admin.command("ping")
    yield
    # TODO 2: al APAGAR (después del yield): cierra la conexión con await db.cerrar()


app = FastAPI(
    title="API de la Biblioteca",
    # TODO 3: completa la documentación de Swagger:
    #   description="..."  (acepta Markdown, por ejemplo **negritas**)
    #   version="1.0.0"
    #   openapi_tags=[{"name": "Libros", "description": "Crear, consultar, actualizar y borrar libros"}]
    lifespan=lifespan,
)

# TODO 4: conecta el router de libros a la app:  app.include_router(libros.router)


@app.get("/", tags=["Inicio"], summary="Comprobar que la API funciona")
def inicio():
    return {"mensaje": "API de la Biblioteca. Documentación en /docs"}
