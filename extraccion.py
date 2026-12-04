# Para comenzar a trabajar en el proyecto final, lo primero que se nos pide es investigar un tema relevante y que tenga impacto en la humanidad, en nuestro caso, hablaremos
# sobre el impacto de las redes sociales en las personas, consultando los datos almacenados dentro de la página kaggle (créditos en el documento final)

""" Primero que nada descarguemos y usemos las librerias necesarias para hacer
 web scraping en la página, ya que no esta permitido descargar ningún archivo
 con datos y utilizarlo"""

import time
import pandas as pd
from selenium import webdriver
from selenium.common import StaleElementReferenceException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager


# Aquí comieza la extración de los datos de la pagina. Configuramos selenium de chrome
def extraer_datos():
    s = Service(ChromeDriverManager().install())
    opc = Options()
    opc.add_argument("--window-size=1920x1080")

    navegador = webdriver.Chrome(service=s, options=opc)
    navegador.get("https://www.kaggle.com/code/saadatkhalid/social-media-vs-emotions-eda-model-99-acc/input?select=train.csv")

    time.sleep(8) # Descanso para que no nos bloqueen

    # Viendo los datos antes pudimos crear un diccionario donde iran guardados datos como edad, genero, tiempo en redes sociales, etc.
    datos = {
        "id": [],
        "edad": [],
        "genero": [],
        "red_social_mas_usada": [],
        "tiempo_redes_minutos": [],
        "posts_al_dia": [],
        "likes_al_dia": [],
        "comentarios_al_dia": [],
        "mensajes_al_dia": [],
        "estado_emocional": []
    }

    registros_objetivo = 350 # En los datos se encuentran un total de 1000 los cuales si tarda un tiempo en encontralos asi que lo redujimos para acelerar un poco
    intentos_sin_cambios = 0 # Para parar el proceso si no se está accediendo a los datos

    while len(datos["id"]) < registros_objetivo and intentos_sin_cambios < 15:
        registros_previos = len(datos["id"])

        try:
            filas = navegador.find_elements(By.TAG_NAME, "tr") # Búsqueda de las filas de datos

            for fila in filas:
                try:
                    col = fila.find_elements(By.TAG_NAME, "td") # Búsqueda del valor en las columnas
                    col_text = [ele.text.strip() for ele in col] # Un ciclo reducido para recorrer el valor de las columnas

                    if len(col_text) == 10 and not any('unique values' in c for c in col_text): # Con esto se revisa si las contienen los 10 datos que buscamos y si ninguno de esos corresponde a un título
                        if col_text[0] not in datos["id"]:
                            datos["id"].append(col_text[0])
                            datos["edad"].append(col_text[1])
                            datos["genero"].append(col_text[2])
                            datos["red_social_mas_usada"].append(col_text[3])
                            datos["tiempo_redes_minutos"].append(col_text[4])
                            datos["posts_al_dia"].append(col_text[5])
                            datos["likes_al_dia"].append(col_text[6])
                            datos["comentarios_al_dia"].append(col_text[7])
                            datos["mensajes_al_dia"].append(col_text[8])
                            datos["estado_emocional"].append(col_text[9]) #agregamos

        # Estos excepts ayudan a que no se rompa el código si se mueve o actualiza algo dentro de la página y
        # Se recomienda hacer un desplazamiento en la página abierta para ayudar a cargar más fácil los datos
                except StaleElementReferenceException:
                    continue

        except StaleElementReferenceException:
            continue

        if len(datos["id"]) > 0:
            df_temp = pd.DataFrame(datos)
            df_temp.to_csv("datos_redes_sociales.csv", index=False)

        print(f"Registros obtenidos: {len(datos['id'])} / {registros_objetivo}")

        if len(datos["id"]) >= registros_objetivo: # Detener si ya se cumplió la meta
            break

        if len(datos["id"]) == registros_previos:
            intentos_sin_cambios += 1
        else:
            intentos_sin_cambios = 0

        try:
            # Código de desplazamiento para cargar más datos (scroll), se tuvo que investigar aparte
            ultima_fila = filas[-1]
            navegador.execute_script("arguments[0].scrollIntoView(true);", ultima_fila)
        except Exception:
            navegador.execute_script("window.scrollBy(0, 800);")

        time.sleep(2) # Otro descanso

    navegador.quit()
 
    return datos # Después de la extracción, devolvemos lo que extraimos


if __name__ == "__main__":
    df = pd.DataFrame(extraer_datos())
    df.to_csv("datos_redes_sociales.csv", index=False) #convertimos los datos en un archivo csv para trabajar en los siguientes puntos y lo guardamos

    print(f"\n--- EXTRACCIÓN COMPLETADA ---")
    print(f"Total de registros recolectados: {len(df)}")
