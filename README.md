# Proyecto Web Scraping

## 1. Descripción del proyecto

Proyecto académico desarrollado con Python para extraer información de libros del sitio web Books to Scrape, almacenar los datos en MongoDB y realizar un análisis y visualización mediante Power BI.

## 2. Objetivos

- Aplicar técnicas de Web Scraping con Python.
- Extraer información de libros de una página web.
- Almacenar los datos en una base de datos NoSQL (MongoDB).
- Implementar operaciones CRUD.
- Analizar y visualizar los datos mediante Power BI.

## 3. Tecnologías utilizadas

- Python
- Requests
- BeautifulSoup
- Pandas
- MongoDB
- MongoDB Compass
- Power BI
- Visual Studio Code
- GitHub

## 4. Fuente de datos

Books to Scrape: https://books.toscrape.com/

## 5. Estructura del proyecto

- scraping_libros.py: realiza la extracción de información de los libros.
- conexion_mongodb.py: verifica la conexión con MongoDB.
- importar_mongodb.py: importa los datos del archivo CSV a MongoDB.
- operaciones_crud.py: desarrolla las operaciones CRUD.
- libros_extraidos.csv: almacena los datos extraídos.

## 6. Base de datos

- Base de datos: db_libros
- Colección principal: libros
- Colección adicional: editoriales (utilizada para realizar pruebas CRUD).

## 7. Requisitos e instalación

Para ejecutar el proyecto se necesita:

- Python 3.x
- MongoDB Server
- MongoDB Compass
- Power BI Desktop

Instalar las librerías de Python mediante:

bash
pip install -r requirements.txt

## 8. Autoría

Proyecto académico de Ingeniería de Sistemas e Informática.
