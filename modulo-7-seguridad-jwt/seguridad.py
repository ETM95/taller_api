"""Contraseñas cifradas y tokens JWT.

- Las contraseñas NUNCA se guardan en texto plano: se guarda su hash (Argon2).
- Un JWT es un texto firmado con tres partes: encabezado.datos.firma
  Si alguien modifica los datos, la firma deja de coincidir y el token se rechaza.
"""
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from config import settings

password_hash = PasswordHash.recommended()  # usa Argon2


def hashear_password(password: str) -> str:
    # TODO 1: devuelve el hash de la contraseña:  password_hash.hash(password)
    ...


def verificar_password(password: str, hash_guardado: str) -> bool:
    # TODO 2: compara la contraseña con el hash:  password_hash.verify(password, hash_guardado)
    ...


def crear_token(email: str) -> str:
    """Crea un JWT con el email del usuario (sub) y una fecha de expiración (exp)."""
    # TODO 3:
    #   - calcula cuándo vence: ahora (datetime.now(timezone.utc)) + timedelta(minutes=settings.jwt_minutos)
    #   - arma los datos:       {"sub": email, "exp": expira}
    #   - firma y devuelve:     jwt.encode(datos, settings.jwt_secreto, algorithm=settings.jwt_algoritmo)
    ...


def leer_token(token: str) -> str | None:
    """Devuelve el email del token, o None si es falso o ya expiró."""
    # TODO 4:
    #   try:
    #       datos = jwt.decode(token, settings.jwt_secreto, algorithms=[settings.jwt_algoritmo])
    #       devuelve datos.get("sub")
    #   except jwt.InvalidTokenError:
    #       devuelve None
    ...
