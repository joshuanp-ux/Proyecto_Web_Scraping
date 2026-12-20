
import pandas as pd
from pymongo import MongoClient
from pathlib import Path

try:
    # 1. Conectar con MongoDB
    cliente = MongoClient("mongodb://localhost:27017/")
    cliente.admin.command("ping")

    # 2. Seleccionar base de datos y colección
    db = cliente["db_libros"]
    coleccion = db["libros"]

    # 3. Ubicar el archivo CSV
    ruta_csv = Path(__file__).parent / "libros_extraidos.csv"

    # 4. Leer los datos
    df = pd.read_csv(ruta_csv, encoding="utf-8-sig")

    # 5. Verificar las columnas
    columnas = [
        "titulo",
        "precio",
        "disponibilidad",
        "calificacion",
        "url_imagen",
        "url_producto"
    ]

    if not all(col in df.columns for col in columnas):
        raise ValueError("El CSV no contiene todas las columnas requeridas.")

    # 6. Evitar una importación duplicada
    if coleccion.count_documents({}) > 0:
        print("La colección ya contiene documentos.")
        print("No se realizó otra importación para evitar duplicados.")

    else:
        # 7. Preparar los documentos
        df = df[columnas].copy()
        df["precio"] = pd.to_numeric(df["precio"])
        df["calificacion"] = pd.to_numeric(
            df["calificacion"], downcast="integer"
        )

        documentos = df.to_dict(orient="records")

        # 8. Insertar los documentos en MongoDB
        resultado = coleccion.insert_many(documentos)

        # 9. Mostrar resultados
        print("IMPORTACIÓN FINALIZADA CORRECTAMENTE")
        print("Base de datos:", db.name)
        print("Colección:", coleccion.name)
        print("Documentos insertados:", len(resultado.inserted_ids))
        print("Total de documentos:", coleccion.count_documents({}))

except Exception as e:
    print("ERROR DURANTE LA IMPORTACIÓN:", e)

finally:
    if "cliente" in locals():
        cliente.close()
