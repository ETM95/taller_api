# Módulo 1: ¿Qué es MongoDB?

MongoDB guarda la información como **documentos** parecidos a JSON en lugar de filas de una tabla.

| En una hoja de cálculo o SQL | En MongoDB |
| --- | --- |
| Base de datos | Base de datos |
| Tabla u hoja | Colección |
| Fila | Documento |
| Columna | Campo |

## Archivos

| Archivo | Qué haces |
| --- | --- |
| `libro_como_tabla.csv` | Un libro visto como fila de una tabla (solo léelo) |
| `libro_como_documento.json` | ✏️ Escribe el mismo libro como documento JSON |
| `explorar.js` | ✏️ Escribe los comandos para explorar el servidor |

## Práctica

1. Conéctate con Compass a `mongodb://localhost:27017` y observa las bases del sistema (`admin`, `config`, `local`). No las modifiques.
2. Abre `libro_como_tabla.csv` y escribe ese libro en `libro_como_documento.json`. Recuerda las cinco reglas de JSON:
   - las llaves `{ }` encierran el documento;
   - los nombres de campo van entre comillas dobles;
   - el texto va entre comillas; los números y `true`/`false`, sin comillas;
   - los géneros son una **lista** entre corchetes `[ ]`.
3. Abre `mongosh` y completa los `TODO` de `explorar.js`, escribiendo cada comando en la consola.
