# Módulo 5: Búsquedas y filtros

`main.py` es la API del módulo 4 terminada: si te atrasaste, sigue desde aquí. Si terminaste la tuya, puedes continuar en tu propio archivo.

| Operador | Significa | Ejemplo |
| --- | --- | --- |
| (ninguno) | igual a | `{"disponible": true}` |
| `$ne` | distinto de | `{"autor": {"$ne": "Juan Rulfo"}}` |
| `$gt` / `$gte` | mayor que / mayor o igual | `{"anio": {"$gte": 1960}}` |
| `$lt` / `$lte` | menor que / menor o igual | `{"anio": {"$lt": 1960}}` |
| `$in` | está en una lista | `{"autor": {"$in": ["Octavio Paz", "Juan Rulfo"]}}` |
| `$regex` | contiene un texto | `{"autor": {"$regex": "rulfo", "$options": "i"}}` |

## Pasos

1. `python seed.py` para cargar 200 libros (borra los de práctica).
2. Completa los `TODO` de `filtros.js` en `mongosh`.
3. Completa los `TODO` de `listar_libros` en `main.py`.
4. `fastapi dev main.py` y prueba en `/docs`:
   - `/libros?autor=rulfo`
   - `/libros?disponible=true`
   - `/libros?pagina=2&por_pagina=10`
