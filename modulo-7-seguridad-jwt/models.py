"""Modelos Pydantic de libros, usuarios y tokens."""
from pydantic import BaseModel, EmailStr, Field


class LibroEntrada(BaseModel):
    """Lo que el cliente envía para crear o actualizar un libro."""

    titulo: str = Field(min_length=1, examples=["Pedro Páramo"])
    autor: str = Field(min_length=1, examples=["Juan Rulfo"])
    anio: int = Field(ge=0, le=2100, examples=[1955])
    disponible: bool = Field(default=True, examples=[True])


class LibroSalida(LibroEntrada):
    """Lo que la API devuelve: los mismos campos más el id."""

    id: str = Field(examples=["6745f1c2a1b2c3d4e5f60718"])


class Mensaje(BaseModel):
    detail: str


# ---------- Usuarios (NUEVO en el módulo 7) ----------
# TODO 1: UsuarioRegistro, lo que llega al crear una cuenta:
#   email: EmailStr        (valida que sea un email real; ejemplo "ana@ejemplo.com")
#   nombre: str            (al menos 1 carácter)
#   password: str          (al menos 8 caracteres)


# TODO 2: UsuarioSalida, lo que devuelve la API: id, email y nombre.
#   ¡NUNCA incluyas la contraseña, ni siquiera cifrada!


# ---------- Token ----------
# TODO 3: Token, la respuesta del login:
#   access_token: str
#   token_type: str = "bearer"
