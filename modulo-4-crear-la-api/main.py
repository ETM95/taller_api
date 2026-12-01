"""Módulo 4: tu primera API con FastAPI y MongoDB.

Ejecutar:  fastapi dev main.py   ->   http://localhost:8000/docs
Escribe el código de cada PASO debajo de su comentario, junto con el instructor.
"""

# ── PASO 1: la API más pequeña ───────────────────────────────────────────────
from fastapi import FastAPI

app = FastAPI(title="Biblioteca")


@app.get("/")
def inicio():
    return {"mensaje": "Hola, mi primera API"}


# ── PASO 2: ejecútala ────────────────────────────────────────────────────────
# En la terminal:  fastapi dev main.py
# Abre http://localhost:8000/docs, pulsa "Try it out" y luego "Execute".
# Cambia el mensaje de arriba, guarda y vuelve a probar: la API se recarga sola.


# ── PASO 3: conectar con MongoDB y definir el modelo ─────────────────────────
# TODO: importa ObjectId (de bson), HTTPException (de fastapi),
#       BaseModel (de pydantic) y AsyncMongoClient (de pymongo).
#
# TODO: crea el cliente con la cadena de conexión "mongodb://localhost:27017"
#       y guarda en la variable db la base "biblioteca".
#
# TODO: crea la clase Libro(BaseModel) con los campos:
#       titulo (str), autor (str), anio (int) y disponible (bool, por defecto True)


# ── PASO 4: POST /libros  → crear un libro ───────────────────────────────────
# TODO: @app.post("/libros", status_code=201)
#       async def crear_libro(libro: Libro):
#   - guarda el libro con insert_one(libro.model_dump())   (¡no olvides await!)
#   - responde con el id nuevo (str(resultado.inserted_id)) y los datos del libro


# ── PASO 5: GET /libros  → listar los libros ─────────────────────────────────
# TODO: escribe la función a_json(doc) que cambia "_id" (ObjectId) por "id" (texto)
#       Pista: doc["id"] = str(doc.pop("_id"))
#
# TODO: @app.get("/libros")
#   - busca con db.libros.find().to_list(100)   (el await va antes de todo)
#   - responde la lista pasando cada libro por a_json


# ── PASO 6: GET /libros/{id}  → obtener un libro ─────────────────────────────
# TODO: escribe validar_id(id) que responda 400 si el id no es válido
#       Pista: ObjectId.is_valid(id)  y  raise HTTPException(status_code=400, detail="...")
#
# TODO: @app.get("/libros/{id}")
#   - busca con find_one({"_id": validar_id(id)})
#   - si no existe (None), responde 404


# ── PASO 7: PUT /libros/{id}  → actualizar un libro ──────────────────────────
# TODO: @app.put("/libros/{id}")  recibe id y libro: Libro
#   - usa update_one con {"$set": libro.model_dump()}
#   - si resultado.matched_count == 0, responde 404


# ── PASO 8: DELETE /libros/{id}  → borrar un libro ───────────────────────────
# TODO: @app.delete("/libros/{id}", status_code=204)
#   - usa delete_one
#   - si resultado.deleted_count == 0, responde 404
