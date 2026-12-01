# Módulo 7: Seguridad con JWT y CORS

Este proyecto es el **módulo 6 terminado**: si te atrasaste, sigue desde aquí. Vas a agregar cuentas de usuario, inicio de sesión con **JWT** y **CORS**.

```
modulo-7-seguridad-jwt/
├── .env.example      # incluye JWT_SECRETO y CORS_ORIGENES
├── config.py         # ya incluye la configuración de JWT y CORS
├── database.py       # singleton (igual que el módulo 6)
├── models.py         # ✏️ agrega usuarios y token
├── seguridad.py      # ✏️ hash de contraseñas y JWT
├── dependencias.py   # ✏️ get_usuario_actual
├── routers/
│   ├── auth.py       # ✏️ /auth/registro, /auth/login, /auth/yo
│   └── libros.py     # ✏️ protege POST, PUT y DELETE
└── main.py           # ✏️ índice único, CORS y router de auth
```

## Antes de empezar

```bash
cp .env.example .env    # Windows: copy .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"   # pega el resultado en JWT_SECRETO
```

## Orden de trabajo

| # | Archivo | Qué haces |
| --- | --- | --- |
| 1 | `models.py` | `UsuarioRegistro`, `UsuarioSalida` y `Token` |
| 2 | `seguridad.py` | Hashear y verificar contraseñas; crear y leer tokens |
| 3 | `dependencias.py` | `get_usuario_actual`: del token al usuario, o 401 |
| 4 | `routers/auth.py` | Registro, login y perfil |
| 5 | `main.py` | Índice único en email, CORS e `include_router(auth.router)` |
| 6 | `routers/libros.py` | Proteger crear, actualizar y borrar |

## El flujo completo

1. `POST /auth/registro`: guarda el usuario con su contraseña **cifrada**.
2. `POST /auth/login`: si el email y la contraseña son correctos, devuelve un **token JWT**.
3. El cliente envía el token en cada petición: `Authorization: Bearer <token>`.
4. `get_usuario_actual` revisa la firma y la expiración; si falla, responde **401**.

## Comprueba tu trabajo

1. `fastapi dev main.py` y abre http://localhost:8000/docs.
2. Crea una cuenta con `POST /auth/registro`. Si la repites, debe responder **409**.
3. Pulsa **Authorize**, escribe tu email en *username* y tu contraseña.
4. `POST /libros` funciona; pulsa **Logout** y verás que responde **401**. `GET /libros` sigue siendo público.
5. Pega tu token en https://jwt.io y lee sus datos (`sub` y `exp`).
