# Módulo 3: Crear documentos

Un documento es un conjunto de pares **campo: valor**. Cada documento tiene un `_id` único; si no lo envías, MongoDB crea un **ObjectId**.

Las cuatro operaciones básicas son el **CRUD**:

| Operación | Comando en mongosh |
| --- | --- |
| Crear | `insertOne`, `insertMany` |
| Leer | `find`, `findOne`, `countDocuments` |
| Actualizar | `updateOne`, `updateMany` (siempre con un operador como `$set`) |
| Borrar | `deleteOne`, `deleteMany` |

## Archivos

| Archivo | Qué haces |
| --- | --- |
| `crud.js` | ✏️ Cada operación, junto con el instructor |
| `practica.js` | ✏️ La práctica del módulo, por tu cuenta |
| `libro_para_compass.json` | Documento listo para pegar en Compass (Add data → Insert document) |

> En `mongosh` los nombres de campo pueden ir sin comillas; en el JSON de Compass sí las llevan.

## Ejecutar la práctica completa

```bash
mongosh "mongodb://localhost:27017" practica.js
```

Si todo está bien, al final verás `Libros en la colección: 4`.
