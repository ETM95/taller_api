"""Registro, inicio de sesión y perfil del usuario."""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pymongo.errors import DuplicateKeyError

from database import get_db
from dependencias import get_usuario_actual
from models import Token, UsuarioRegistro, UsuarioSalida
from seguridad import crear_token, hashear_password, verificar_password

router = APIRouter(prefix="/auth", tags=["Autenticación"])


def a_usuario(doc: dict) -> dict:
    """Convierte el documento de MongoDB en lo que devuelve la API (sin contraseña)."""
    return {"id": str(doc["_id"]), "email": doc["email"], "nombre": doc["nombre"]}


# TODO 1: POST /auth/registro → crear una cuenta (201)
#   @router.post("/registro", response_model=UsuarioSalida, status_code=status.HTTP_201_CREATED, summary="Crear una cuenta")
#   async def registro(datos: UsuarioRegistro, db=Depends(get_db)):
#   - arma el documento con email, nombre y "password_hash": hashear_password(datos.password)
#   - guárdalo con insert_one dentro de un try:
#       si lanza DuplicateKeyError, responde 409 "Ese email ya está registrado"
#   - agrega el _id al documento (resultado.inserted_id) y devuelve a_usuario(usuario)


# TODO 2: POST /auth/login → iniciar sesión y obtener un token
#   @router.post("/login", response_model=Token, summary="Iniciar sesión y obtener un token")
#   async def login(form: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
#   - el email llega en form.username y la contraseña en form.password
#   - busca el usuario por email
#   - si no existe o verificar_password(...) es False, responde 401
#     "Email o contraseña incorrectos" con headers={"WWW-Authenticate": "Bearer"}
#   - devuelve {"access_token": crear_token(usuario["email"]), "token_type": "bearer"}


# TODO 3: GET /auth/yo → ver mi perfil (requiere token)
#   @router.get("/yo", response_model=UsuarioSalida, summary="Ver mi perfil")
#   async def yo(usuario: dict = Depends(get_usuario_actual)):
#   - devuelve a_usuario(usuario)
