import pandas as pd
from swap_datos import acomodar_datos
def trasnformacion_datos(df: pd.DataFrame):

    #Columnas numéricas
    numericas = ["id","edad","tiempo_redes_minutos","posts_al_dia","likes_al_dia",
        "comentarios_al_dia","mensajes_al_dia"]

    #Convertir las columnas a datos numéricos
    for columna in numericas:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    #Columnas categóricas
    categoricas = ["genero","red_social_mas_usada","estado_emocional"]

    #Convertir las columnas a datos categóricos
    for columna in categoricas:
        df[columna] = df[columna].astype("category")

    #Comprobar los tipos de datos
    print(df.dtypes)

    return df

def detectar_nulos(df: pd.DataFrame):

    #Datos nulos por columna
    print(df.isnull().sum())

    #Total de datos nulos
    print(df.isnull().sum().sum())

    #Porcentaje de datos nulos
    print(df.isnull().sum() / len(df) * 100)

def detectar_categorias(df: pd.DataFrame):

    categoricas = ["genero", "red_social_mas_usada", "estado_emocional"]

    #Mostrar los valores únicos de cada columna categórica
    for columna in categoricas:
        print(f"\nValores únicos de {columna}:")
        print(df[columna].unique())

df = pd.read_csv("datos_redes_sociales2.csv", dtype=str)
df = acomodar_datos(df)
df = trasnformacion_datos(df)
detectar_nulos(df)
detectar_categorias(df)
df.to_csv("datos_redes_sociales2.csv", index=False)