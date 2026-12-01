# Módulo 6: Arquitectura y Swagger

Vas a organizar la API del módulo 5 como un proyecto profesional, separada en archivos.

```
modulo-6-arquitectura/
├── .env.example     # plantilla de configuración (cópiala como .env)
├── config.py        # ✏️ lee .env con pydantic-settings
├── database.py      # ✏️ conexión a MongoDB con patrón Singleton
├── models.py        # ✏️ LibroEntrada y LibroSalida
├── routers/
│   └── libros.py    # ✏️ endpoints de libros con APIRouter
└── main.py          # ✏️ app, lifespan y Swagger
```

## Orden de trabajo

| # | Archivo | Qué haces | Concepto |
| --- | --- | --- | --- |
| 1 | `config.py` | Declarar `mongo_uri` y `db_name` | Variables de entorno |
| 2 | `database.py` | Completar `__new__` y `get_db` | Singleton |
| 3 | `models.py` | `Field` con ejemplos y `LibroSalida` | Modelos de entrada y salida |
| 4 | `routers/libros.py` | Traer los 4 endpoints del módulo 5 | `APIRouter`, `Depends`, `response_model` |
| 5 | `main.py` | `lifespan`, metadatos e `include_router` | Ciclo de vida y Swagger |

## Ejecutar

```bash
cp .env.example .env    # Windows: copy .env.example .env
fastapi dev main.py
```

## Comprueba tu trabajo

1. En http://localhost:8000/docs los endpoints aparecen agrupados en **Libros**, con ejemplos y esquemas.
2. Abre también http://localhost:8000/redoc y http://localhost:8000/openapi.json.
3. Prueba el singleton en una terminal de Python dentro de esta carpeta:

```python
from database import Database
print(Database() is Database())   # debe imprimir True
```
