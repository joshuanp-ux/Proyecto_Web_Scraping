
from pymongo import MongoClient

try:
    # Conectar con MongoDB
    cliente = MongoClient("mongodb://localhost:27017/")

    db = cliente["db_libros"]
    coleccion = db["libros"]

    print("=" * 50)
    print("CONSULTAS DE LIBROS EN MONGODB")
    print("=" * 50)

    # 1. Consultar el total de libros
    total = coleccion.count_documents({})
    print("\nTotal de libros:", total)

    # 2. Consultar un libro específico
    libro = coleccion.find_one(
        {"titulo": "A Light in the Attic"}
    )

    print("\nLIBRO ENCONTRADO:")
    if libro:
        print("Título:", libro["titulo"])
        print("Precio:", libro["precio"])
        print("Disponibilidad:", libro["disponibilidad"])
        print("Calificación:", libro["calificacion"])
    else:
        print("Libro no encontrado.")

    # 3. Consultar libros con precio mayor a 50
    print("\nLIBROS CON PRECIO MAYOR A 50:")

    resultados = coleccion.find(
        {"precio": {"$gt": 50}}
    ).limit(5)

    for libro in resultados:
        print(
            libro["titulo"],
            "- Precio: £",
            libro["precio"]
        )

    # 4. ACTUALIZAR UN DOCUMENTO DE PRUEBA
    print("\nACTUALIZACION DE DOCUMENTO:")

    resultado = coleccion.update_one(
        {"titulo": "A Light in the Attic"},
        {"$set": {"observacion": "Libro verificado"}}
    )

    if resultado.modified_count > 0:
        print("Documento actualizado correctamente.")
    else:
        print("No se realizaron modificaciones.")

    # Verificar la actualización
    libro_actualizado = coleccion.find_one(
        {"titulo": "A Light in the Attic"}
    )

    print("Nueva observacion:",
          libro_actualizado.get("observacion"))

    
    # 5. CREAR UN DOCUMENTO DE PRUEBA
    print("\nCREANDO LIBRO DE PRUEBA:")

    libro_prueba = {
        "titulo": "Libro de prueba CRUD",
        "precio": 10.00,
        "disponibilidad": "In stock",
        "calificacion": 5,
        "url_imagen": "",
        "url_producto": "",
        "tipo": "prueba"
    }

    coleccion.insert_one(libro_prueba)
    print("Libro de prueba creado.")

    # 6. ELIMINAR EL DOCUMENTO DE PRUEBA
    print("\nELIMINANDO LIBRO DE PRUEBA:")

    resultado = coleccion.delete_one(
        {"tipo": "prueba"}
    )

    if resultado.deleted_count > 0:
        print("Documento eliminado correctamente.")
    else:
        print("No se encontró el documento.")

    # 7. VERIFICAR LA ELIMINACIÓN
    total = coleccion.count_documents({})
    print("Total de libros después de eliminar:", total)


    # 8. OPERACION CREATE: INSERTAR DOCUMENTO
    print("\nINSERTANDO NUEVO DOCUMENTO:")

    nuevo_libro = {
        "titulo": "Nuevo libro de prueba CRUD",
        "precio": 25.50,
        "disponibilidad": "In stock",
        "calificacion": 4,
        "url_imagen": "",
        "url_producto": "",
        "tipo": "prueba_create"
    }

    resultado = coleccion.insert_one(nuevo_libro)

    print("Documento insertado correctamente.")
    print("ID generado:", resultado.inserted_id)
    print("Total de documentos:", coleccion.count_documents({}))

    cliente.close()

except Exception as e:
    print("Error:", e)
