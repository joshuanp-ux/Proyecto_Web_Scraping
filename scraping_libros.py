
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# URL inicial del catalogo
url = "https://books.toscrape.com/"

# Configurar la sesion HTTP
sesion = requests.Session()
sesion.headers.update({
    "User-Agent": "Mozilla/5.0"
})

# Lista para almacenar los libros
lista_libros = []

# Diccionario para convertir calificaciones
calificaciones = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

# Control de paginacion
pagina_actual = url
numero_pagina = 1

print("INICIANDO EXTRACCION DE LIBROS")
print("=" * 50)

while pagina_actual:

    # Solicitar contenido de la pagina
    respuesta = sesion.get(pagina_actual, timeout=20)
    respuesta.raise_for_status()

    # Corregir codificacion del contenido
    respuesta.encoding = "utf-8"

    # Analizar HTML
    soup = BeautifulSoup(respuesta.text, "html.parser")

    # Buscar libros de la pagina
    libros = soup.select("article.product_pod")

    # Recorrer cada libro
    for libro in libros:

        titulo = libro.select_one("h3 a")["title"]

        precio_texto = libro.select_one(
            "p.price_color"
        ).get_text(strip=True)

        precio = float(
            precio_texto.replace("£", "").replace("Â", "")
        )

        disponibilidad = libro.select_one(
            "p.instock.availability"
        ).get_text(strip=True)

        elemento_rating = libro.select_one(
            "p.star-rating"
        )

        rating_texto = elemento_rating.get("class")[1]
        calificacion = calificaciones.get(rating_texto, 0)

        imagen = libro.select_one(
            "div.image_container img"
        )

        url_imagen = urljoin(
            pagina_actual,
            imagen.get("src")
        )

        enlace = libro.select_one(
            "div.image_container a"
        )

        url_producto = urljoin(
            pagina_actual,
            enlace.get("href")
        )

        # Guardar informacion del libro
        lista_libros.append({
            "titulo": titulo,
            "precio": precio,
            "disponibilidad": disponibilidad,
            "calificacion": calificacion,
            "url_imagen": url_imagen,
            "url_producto": url_producto
        })

    print(
        f"Pagina {numero_pagina}: "
        f"{len(libros)} libros extraidos"
    )

    # Buscar el enlace de la siguiente pagina
    siguiente = soup.select_one("li.next a")

    if siguiente:
        pagina_actual = urljoin(
            pagina_actual,
            siguiente.get("href")
        )
        numero_pagina += 1
    else:
        pagina_actual = None

# Convertir los datos en DataFrame
df = pd.DataFrame(lista_libros)

# Exportar los resultados a CSV
df.to_csv(
    "libros_extraidos.csv",
    index=False,
    encoding="utf-8-sig"
)

# Mostrar resumen
print("\n" + "=" * 50)
print("EXTRACCION FINALIZADA")
print("Total de paginas:", numero_pagina)
print("Total de libros:", len(lista_libros))
print("Archivo generado: libros_extraidos.csv")

# Mostrar los primeros cinco registros
print("\nMUESTRA DE LOS PRIMEROS 5 LIBROS:")
print(df.head().to_string(index=False))
