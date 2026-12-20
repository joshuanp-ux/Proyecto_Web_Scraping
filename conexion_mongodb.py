
from pymongo import MongoClient

try:
    # Conectar con MongoDB local
    cliente = MongoClient(
        "mongodb://localhost:27017/",
        serverSelectionTimeoutMS=5000
    )

    # Verificar conexión con el servidor
    cliente.admin.command("ping")

    print("CONEXIÓN EXITOSA CON MONGODB")

    # Seleccionar la base de datos
    db = cliente["db_libros"]

    # Seleccionar la colección
    coleccion = db["libros"]

    print("Base de datos:", db.name)
    print("Colección:", coleccion.name)

    cliente.close()

except Exception as e:
    print("ERROR DE CONEXIÓN:", e)
