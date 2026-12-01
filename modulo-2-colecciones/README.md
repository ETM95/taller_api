# Módulo 2: ¿Qué es una colección?

Una colección es un grupo de documentos del mismo tipo dentro de una base de datos.

```
Servidor de MongoDB
└── Base de datos: biblioteca
    └── Colección: libros
        └── Documentos: cada libro
```

- La base y la colección se crean solas al insertar el primer documento.
- Nombra las colecciones en minúsculas y en plural: `libros`, `usuarios`.

## Práctica

1. En Compass crea la base `biblioteca` con la colección `libros`.
2. Completa los `TODO` de `colecciones.js` y prueba cada comando en `mongosh`.
