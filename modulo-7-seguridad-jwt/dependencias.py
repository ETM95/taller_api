"""Dependencias reutilizables: obtener el usuario a partir del token."""
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from database import get_db
from seguridad import leer_token

# Le dice a FastAPI (y a Swagger) dónde se obtiene el token.
# Gracias a esto aparece el botón "Authorize" en /docs.
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")

NO_AUTORIZADO = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Token inválido o expirado",
    headers={"WWW-Authenticate": "Bearer"},
)


async def get_usuario_actual(token: str = Depends(oauth2), db=Depends(get_db)) -> dict:
    # TODO:
    #   1. Obtén el email del token con leer_token(token)
    #   2. Si es None, lanza NO_AUTORIZADO  (raise NO_AUTORIZADO)
    #   3. Busca el usuario en db.usuarios con find_one({"email": email})  (¡await!)
    #   4. Si no existe, lanza NO_AUTORIZADO
    #   5. Devuelve el usuario
    ...
