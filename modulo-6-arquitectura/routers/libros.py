"""Endpoints de libros agrupados en un APIRouter."""
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, status

from database import get_db
from models import LibroEntrada, LibroSalida, Mensaje

# prefix se antepone a todas las rutas; tags agrupa los endpoints en Swagger
router = APIRouter(prefix="/libros", tags=["Libros"])

NO_ENCONTRADO = {404: {"model": Mensaje, "description": "El libro no existe"}}


def a_json(doc: dict) -> dict:
    doc["id"] = str(doc.pop("_id"))
    return doc


def validar_id(id: str) -> ObjectId:
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Id inválido")
    return ObjectId(id)


# EJEMPLO: así queda un endpoint con router, Depends y response_model
@router.post(
    "",
    response_model=LibroSalida,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un libro",
)
async def crear_libro(libro: LibroEntrada, db=Depends(get_db)):
    """Guarda un libro nuevo y lo devuelve con su id."""
    resultado = await db.libros.insert_one(libro.model_dump())
    return {"id": str(resultado.inserted_id), **libro.model_dump()}


# TODO: trae aquí los otros 4 endpoints de tu main.py del módulo 5
# (o de ../modulo-5-filtros/main.py) y adáptalos como el ejemplo de arriba:
#   1. Cambia @app por @router y quita "/libros" de la ruta
#      ("/libros" → ""   y   "/libros/{id}" → "/{id}")
#   2. Agrega el parámetro db=Depends(get_db) a cada función
#   3. Agrega response_model:  list[LibroSalida] al listar, LibroSalida en los demás
#   4. Agrega summary="..." y, donde aplique, responses=NO_ENCONTRADO
#   5. Cambia Libro por LibroEntrada
#
#   GET    ""      listar_libros    (con filtros y paginación)
#   GET    "/{id}" obtener_libro
#   PUT    "/{id}" actualizar_libro
#   DELETE "/{id}" borrar_libro     (status_code=status.HTTP_204_NO_CONTENT)
