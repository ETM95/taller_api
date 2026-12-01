# Módulo 8 (opcional): Relaciones entre colecciones

Este reto no se ve en el taller: es para quien termine antes o quiera seguir practicando en casa. Trabaja sobre tu proyecto del módulo 6 o 7.

Cada préstamo guarda el `libro_id` del libro prestado; así se relacionan las colecciones `libros` y `prestamos`.

## Reto

1. Crea en `models.py` un modelo `PrestamoEntrada` con `libro_id` (str), `lector` (str) y `fecha_devolucion` (date).
2. Crea `routers/prestamos.py` con `APIRouter(prefix="/prestamos", tags=["Préstamos"])` y conéctalo en `main.py`.
3. Implementa estas rutas:

| Ruta | Qué hace |
| --- | --- |
| `POST /prestamos` | Presta un libro: 404 si el libro no existe, 409 si ya está prestado (`disponible: false`). Marca el libro como no disponible |
| `GET /prestamos?lector=` | Lista los préstamos, con filtro opcional por lector |
| `POST /prestamos/{id}/devolver` | Marca el préstamo como devuelto y vuelve a poner el libro como disponible |

## Pistas

- Para guardar una fecha usa `model_dump(mode="json")`: convierte `date` en texto.
- Valida `libro_id` con la misma función `validar_id` de los libros.

## Comprueba tu trabajo

1. Crea un libro y copia su `id`.
2. Préstalo con `POST /prestamos` (`fecha_devolucion` en formato `2026-12-15`).
3. Intenta prestarlo otra vez: debe responder 409.
4. Devuélvelo y comprueba en Compass que vuelve a estar disponible.
