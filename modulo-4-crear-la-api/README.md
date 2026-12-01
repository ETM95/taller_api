# Módulo 4: crear la API

Construirás la API de la biblioteca en `main.py`, paso a paso. El paso 1 ya está escrito; los demás están marcados con `TODO`.

| Paso | Qué haces | Qué aprendes |
| --- | --- | --- |
| 1 | `app = FastAPI()` y `@app.get("/")` | Qué es un decorador y cómo FastAPI devuelve JSON |
| 2 | `fastapi dev main.py` y abrir `/docs` | Recarga automática y Swagger |
| 3 | `AsyncMongoClient` y el modelo `Libro` | Cadena de conexión y validación con Pydantic |
| 4 | `POST /libros` | `insert_one`, `model_dump()` y el código 201 |
| 5 | `GET /libros` | Convertir el ObjectId a texto con `a_json` |
| 6 | `GET /libros/{id}` | Parámetros de ruta, `validar_id`, errores 400 y 404 |
| 7 | `PUT /libros/{id}` | `update_one` con `$set` y `matched_count` |
| 8 | `DELETE /libros/{id}` | `delete_one`, `deleted_count` y el código 204 |

| Operación | MongoDB | HTTP | Ruta | Si sale bien |
| --- | --- | --- | --- | --- |
| Crear | `insert_one` | POST | `/libros` | 201 |
| Leer todos | `find` | GET | `/libros` | 200 |
| Leer uno | `find_one` | GET | `/libros/{id}` | 200 |
| Actualizar | `update_one` | PUT | `/libros/{id}` | 200 |
| Borrar | `delete_one` | DELETE | `/libros/{id}` | 204 |

## Ejecutar

```bash
fastapi dev main.py
```

## Comprueba tu trabajo

1. Desde http://localhost:8000/docs crea 3 libros, lístalos, obtén uno por su id, actualízalo y bórralo.
2. Abre Compass y revisa los libros en `biblioteca.libros`.
3. Provoca a propósito un **404** (id `000000000000000000000000`), un **400** (id `abc`) y un **422** (`"anio": "mil novecientos"`) y lee el `detail` de cada respuesta.

> Recuerda: `find()` no lleva `await`; `.to_list()`, `insert_one`, `find_one`, `update_one` y `delete_one` sí.
