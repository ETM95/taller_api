"""Módulo 7: seguridad con JWT y CORS.

Este proyecto es el módulo 6 terminado. Orden sugerido:
models.py → seguridad.py → dependencias.py → routers/auth.py → routers/libros.py → main.py

Antes de ejecutar: copia .env.example como .env y genera tu JWT_SECRETO
Ejecutar: fastapi dev main.py  ->  http://localhost:8000/docs
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from database import Database
from routers import libros


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Al arrancar: crear la conexión (singleton) y comprobar que responde
    db = Database()
    await db.client.admin.command("ping")
    # TODO 1: crea un índice ÚNICO en el email de los usuarios, para que no se repita:
    #   await db.db.usuarios.create_index("email", unique=True)
    yield
    # Al apagar: cerrar la conexión
    await db.cerrar()


app = FastAPI(
    title="API de la Biblioteca",
    description="API del taller **Python, FastAPI y MongoDB**: CRUD de libros con filtros y paginación.",
    version="1.0.0",
    contact={"name": "Taller API con MongoDB"},
    openapi_tags=[
        # TODO 2: agrega la etiqueta {"name": "Autenticación", "description": "Registro, login con JWT y perfil"}
        {"name": "Libros", "description": "Leer es público; escribir requiere token"},
    ],
    lifespan=lifespan,
)

# TODO 3: agrega CORS para que un frontend en otro dominio pueda llamar a la API:
#   app.add_middleware(
#       CORSMiddleware,
#       allow_origins=settings.cors_origenes,
#       allow_credentials=True,
#       allow_methods=["*"],
#       allow_headers=["*"],
#   )

# TODO 4: importa auth junto a libros (from routers import auth, libros)
#         y conecta su router:  app.include_router(auth.router)
app.include_router(libros.router)


@app.get("/", tags=["Inicio"], summary="Comprobar que la API funciona")
def inicio():
    return {"mensaje": "API de la Biblioteca. Documentación en /docs"}
