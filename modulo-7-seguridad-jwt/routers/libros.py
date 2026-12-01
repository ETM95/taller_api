"""Endpoints de libros: leer es público; crear, actualizar y borrar requieren token.

TODO (al final del módulo), cuando dependencias.py esté listo:
  1. Importa get_usuario_actual:  from dependencias import get_usuario_actual
  2. En crear_libro agrega el parámetro  usuario: dict = Depends(get_usuario_actual)
     y guarda quién lo creó:  {**libro.model_dump(), "creado_por": usuario["email"]}
  3. En actualizar_libro y borrar_libro agrega al decorador:
     dependencies=[Depends(get_usuario_actual)]
  4. Documenta el 401 con  responses={**NO_ENCONTRADO, **PROTEGIDO}  y cambia el summary
"""
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, status

from database import get_db
from models import LibroEntrada, LibroSalida, Mensaje

router = APIRouter(prefix="/libros", tags=["Libros"])

NO_ENCONTRADO = {404: {"model": Mensaje, "description": "El libro no existe"}}
PROTEGIDO = {401: {"model": Mensaje, "description": "Falta el token o no es válido"}}


def a_json(doc: dict) -> dict:
    doc["id"] = str(doc.pop("_id"))
    return doc


def validar_id(id: str) -> ObjectId:
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="Id inválido")
    return ObjectId(id)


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


@router.get("", response_model=list[LibroSalida], summary="Listar libros")
async def listar_libros(
    autor: str | None = None,
    disponible: bool | None = None,
    pagina: int = 1,
    por_pagina: int = 10,
    db=Depends(get_db),
):
    """Lista libros con filtros opcionales y paginación."""
    filtro = {}
    if autor:
        filtro["autor"] = {"$regex": autor, "$options": "i"}
    if disponible is not None:
        filtro["disponible"] = disponible
    saltar = (pagina - 1) * por_pagina
    libros = await (
        db.libros.find(filtro).sort("titulo", 1).skip(saltar).limit(por_pagina).to_list()
    )
    return [a_json(l) for l in libros]


@router.get("/{id}", response_model=LibroSalida, responses=NO_ENCONTRADO, summary="Obtener un libro")
async def obtener_libro(id: str, db=Depends(get_db)):
    libro = await db.libros.find_one({"_id": validar_id(id)})
    if libro is None:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return a_json(libro)


@router.put("/{id}", response_model=LibroSalida, responses=NO_ENCONTRADO, summary="Actualizar un libro")
async def actualizar_libro(id: str, libro: LibroEntrada, db=Depends(get_db)):
    resultado = await db.libros.update_one({"_id": validar_id(id)}, {"$set": libro.model_dump()})
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return {"id": id, **libro.model_dump()}


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, responses=NO_ENCONTRADO, summary="Borrar un libro")
async def borrar_libro(id: str, db=Depends(get_db)):
    resultado = await db.libros.delete_one({"_id": validar_id(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
