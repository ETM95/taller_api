# Taller: API con Python, FastAPI y MongoDB

Repositorio de trabajo para el taller de nivel básico. Aquí **construirás tú mismo** el código: cada módulo trae plantillas con instrucciones marcadas como `TODO` que irás completando junto con el instructor.

## Cómo funciona

- Busca los comentarios `TODO` en cada archivo: te dicen qué escribir y traen pistas.
- Los archivos marcados con ✏️ en el README de cada módulo son los que tú completas.
- **Si te atrasas, no pasa nada:** cada módulo empieza con el código del módulo anterior ya terminado. Abre la carpeta siguiente y continúa con el grupo.

## Contenido

```text
taller-api-fastapi-mongodb/
├── README.md
├── requirements.txt               # dependencias de Python
├── modulo-0-preparacion/          # verificar.py: comprueba que tu equipo está listo
├── modulo-1-que-es-mongodb/       # ✏️ un libro como documento JSON y comandos de exploración
├── modulo-2-colecciones/          # ✏️ bases de datos y colecciones en mongosh
├── modulo-3-documentos/           # ✏️ CRUD en mongosh y práctica
├── modulo-4-crear-la-api/         # ✏️ tu API desde cero, en 8 pasos
├── modulo-5-filtros/              # ✏️ filtros y paginación (+ seed.py con 200 libros)
├── modulo-6-arquitectura/         # ✏️ singleton, routers, Depends y Swagger
├── modulo-7-seguridad-jwt/        # ✏️ registro, login con JWT y CORS
└── modulo-8-opcional-prestamos/   # reto opcional para casa
```
## Requisitos

| Herramienta | Versión |
| --- | --- |
| Python | 3.14 |
| MongoDB | 8.0, local (Docker o instalación) o MongoDB Atlas gratuito |
| MongoDB Compass y `mongosh` | Última versión |
| VS Code (con la extensión Python) y Git | Última versión |

## Instalación

```bash
# 1. Descarga el repositorio
git clone <URL-de-este-repositorio>
cd taller-api-fastapi-mongodb

# 2. Crea y activa el entorno virtual
python -m venv .venv
# Windows:        .venv\Scripts\activate
# macOS / Linux:  source .venv/bin/activate

# 3. Instala las dependencias
pip install -r requirements.txt

# 4. Verifica que todo funciona (con MongoDB encendido)
python modulo-0-preparacion/verificar.py
```

Si el último comando termina con `TODO LISTO`, tu equipo está preparado. Si usas Docker, enciende MongoDB con:

```bash
docker run -d --name mongo-taller -p 27017:27017 mongo:8.0
```

## Ejecutar la API de un módulo

```bash
cd modulo-4-crear-la-api
fastapi dev main.py
```

Abre http://localhost:8000/docs para probar los endpoints con Swagger. Para cambiar de módulo, detén la API con `Ctrl+C`.

- Los archivos `.js` son comandos de `mongosh`: escríbelos uno por uno en la consola.
- En los módulos 6 y 7 copia `.env.example` como `.env` antes de ejecutar.
- **Si usas Atlas**, cambia `mongodb://localhost:27017` por tu cadena de conexión (en los módulos 6 y 7 va en `.env`).

## Problemas frecuentes

| Síntoma | Solución |
| --- | --- |
| `python` no se reconoce | En Windows prueba `py`; reinstala Python marcando "Add to PATH" |
| `ModuleNotFoundError: fastapi` | Activa el entorno virtual: debe verse `(.venv)` en la terminal |
| `ServerSelectionTimeoutError` | MongoDB no está encendido o la cadena de conexión es incorrecta |
| `Address already in use` | Ya hay otra API corriendo: ciérrala con `Ctrl+C` o usa `fastapi dev main.py --port 8001` |
| `'coroutine' object is not iterable` | Te faltó un `await` antes de la operación de MongoDB |
| Error 422 en Swagger | El JSON no cumple el modelo: lee el campo `detail` de la respuesta |

## Recursos

- [Documentación de FastAPI (español)](https://fastapi.tiangolo.com/es/)
- [Manual de MongoDB](https://www.mongodb.com/docs/manual/)
- [PyMongo Async](https://pymongo.readthedocs.io/)
- [MongoDB University (cursos gratuitos)](https://learn.mongodb.com/)
