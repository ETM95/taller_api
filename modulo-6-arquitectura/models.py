"""Modelos Pydantic: validan lo que entra y documentan lo que sale (Swagger)."""
from pydantic import BaseModel, Field


class LibroEntrada(BaseModel):
    """Lo que el cliente envía para crear o actualizar un libro (es tu Libro del módulo 4)."""

    titulo: str
    autor: str
    anio: int
    disponible: bool = True
    # TODO 1: mejora cada campo con Field para validar y mostrar ejemplos en Swagger:
    #   titulo: str = Field(min_length=1, examples=["Pedro Páramo"])
    #   autor:  texto de al menos 1 carácter, ejemplo "Juan Rulfo"
    #   anio:   entre 0 y 2100 (ge=0, le=2100), ejemplo 1955
    #   disponible: por defecto True, ejemplo True


# TODO 2: crea LibroSalida, lo que la API devuelve: hereda de LibroEntrada
#   y agrega el campo id: str (ejemplo "6745f1c2a1b2c3d4e5f60718")


class Mensaje(BaseModel):
    """Forma de los errores, para documentarlos en Swagger."""

    detail: str
