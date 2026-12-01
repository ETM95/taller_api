// Módulo 3: práctica
// Ejecutar con: mongosh "mongodb://localhost:27017" practica.js
db = db.getSiblingDB("biblioteca")   // (en un archivo no se puede usar "use")
db.libros.drop()                     // empezar desde cero

// TODO 1: inserta 3 libros, uno por uno, con insertOne
//   "Pedro Páramo", Juan Rulfo, 1955
//   "El laberinto de la soledad", Octavio Paz, 1950
//   "Hasta no verte Jesús mío", Elena Poniatowska, 1969


// TODO 2: inserta 2 libros con un solo insertMany
//   "Aura", Carlos Fuentes, 1962
//   "Balún Canán", Rosario Castellanos, 1957 (no disponible)


// TODO 3: busca los libros de Octavio Paz y muéstralos
//   Pista: printjson(db.libros.find({...}).toArray())


// TODO 4: marca "Aura" como no disponible


// TODO 5: borra "Balún Canán"


// Comprobación: deben quedar 4 libros
print("Libros en la colección:", db.libros.countDocuments())
