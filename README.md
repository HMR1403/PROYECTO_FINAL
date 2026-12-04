Bienvenido a nuestro proyecto final de Programación para la Extracción de Datos, donde pondremos en practica lo aprendido durante el semestre. El proyecto analiza cómo se relacionan el uso diario de redes sociales, las interacciones y las emociones registradas.

Para empezar, descargue el repositorio desde GitHub, descomprima el ZIP y abra en PyCharm la carpeta que contiene menu.py. Configure un entorno virtual con Python 3.13 que es la versión utilizada por el equipo (la compatibilidad con otras versiones queda en duda).

Los paquetes externos que necesitara instalar son:
1. pandas
2. selenium
3. webdriver-manager
4. pyodbc
5. streamlit
6. plotly

puede instalarlos con el siguiente comando desde la terminal:
python -m pip install pandas selenium webdriver-manager pyodbc streamlit plotly


Y otros paquetes que usara pero que ya vienen por defecto son: tkinter, logging, subprocess, sys, time y pathlib

Es necesario tener SQL Server en su dispositivo para poder crear la base de datos con la información que contiene el archivo ped_proyectofinal_bd.sql, debe de abrir el archivo anterior en SQL Server y ejecutarlo antes de la primera carga. Una vez creado debe de guardar el nombre de su servidor y cambiar en el archivo ped_proyectofinal_sql_carga.py en el principio donde se menciona SERVER = "" por el nombre de su servidor.

Si ha cumplido con lo anterior podemos empezar:

Ejecute únicamente el archivo menu.py que le abrirá el menú principal de navegación, en el aparecerán 4 opciones:
1. Extraer datos
2. Limpiar y transformar datos
3. Cargar en SQL
4. Ver dashboards

La opción 1 realizara el proceso de web scraping para obtener los datos en la página de Kaggle, probablemente es el más tardado (tomando de entre 5-20 min) por lo que puede tomar los datos que ya recolectamos en datos_redes_sociales.csv y utilizarlos para las demás secciones, solo colóquelos al mismo nivel de todos los archivos.

La opción 2 limpiara los datos de datos_redes_sociales.csv (sea el que genero en el punto 1 o el que esta precargado), lo que generara un archivo nuevo llamado datos_redes_sociales_limpios.csv que se utilizara en la carga a SQL.

La opción 3 subirá los datos limpios a la base de datos que creo al principio que después serán usados para los dashboards, utilizando la normalización de datos en 3 tablas para manejar relaciones entre datos.

La opción 4 es la más valiosa ya que presenta los dashboards/respuestas a nuestros objetivos planteados, cuando se selecciona se abrirá un página en Chrome donde se empezara por una bienvenida que al terminar de leer puede avanzar a los dashboards que responden a las 3 preguntas.

Cumplido y revisado lo anterior ya puede cerrar todos los programas

NOTAS A CONSIDERAR:

Si la conexión con la base de datos no es posible por drivers, cambie el driver en el archivo ped_proyectofinal_sql_carga.py en la parte del principio donde se menciona DRIVER = "" por la opción de su dispositivo

Se necesita tener instalado Google Chrome con acceso a internet si realizara la extracción de datos de la opción 1

Ejecute la opción 3 una sola vez para el mismo conjunto de datos, si repite la carga, SQL Server detectará los IDs duplicados lo que le mandara un error en la consola. Para volver a ver los resultados, basta con la opción 4.

Si opto por extraer los datos, considere que en la página debe de hacer scroll para que puedan cargar más datos y extraerlos, además de que debe de prestar atención en la consola para saber cuando termino la extracción y cerrar la página de extracción para continuar.

Es necesario estar conectado a la base de datos sql para ver los dashboard, no solamente crear la base, de lo contrario dara error de conexion
