import pandas as pd
#
from swap_datos import acomodar_datos
def trasnformacion_datos(df: pd.DataFrame):

    #Columnas numéricas
    numericas = ["id", "edad", "tiempo_redes_minutos",
        "posts_al_dia", "likes_al_dia",
        "comentarios_al_dia", "mensajes_al_dia"]

    #Convertir columnas a datos numéricos
    for columna in numericas:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

        #Detecta valores negativos
        cantidad = (df[columna] < 0).sum()
        #Si tenemos valores negativos
        if cantidad > 0:
            #Multiplicamos por menos uno
            df.loc[df[columna] < 0, columna] *= -1
            print(f"Se corrigieron {cantidad} valores")

    #Columnas categóricas
    categoricas = ["genero", "red_social_mas_usada","estado_emocional"]

    #Convertir columnas a tipo categórico
    for columna in categoricas:
        df[columna] = df[columna].astype("category")

    #Comprobar tipos de datos
    print(df.dtypes)
    df = df.dropna(thresh=5)
    
    return df

def detectar_nulos(df: pd.DataFrame):

    #Datos nulos por columna
    print(df.isnull().sum())

    #Total de datos nulos
    total_nulos = df.isnull().sum().sum()
    print("\nTotal de nulos:", total_nulos)

    #Porcentaje de datos nulos
    porcentaje = df.isnull().sum() / len(df) * 100
    print(porcentaje)

    return total_nulos

def reemplazar_nulos(df: pd.DataFrame):

    #Columnas numéricas
    numericas = ["edad", "tiempo_redes_minutos",
        "posts_al_dia", "likes_al_dia",
        "comentarios_al_dia", "mensajes_al_dia"]

    #Reemplazar nulos numéricos con la mediana
    for columna in numericas:
        df[columna] = df[columna].fillna(df[columna].median())

    #Columnas categóricas
    categoricas = ["genero", "red_social_mas_usada","estado_emocional"]

    #Reemplazar nulos categóricos
    for columna in categoricas:
        #Convertir la columna a tipo string para poder manipular el texto
        df[columna] = df[columna].astype("string")
        #Reemplazar valores nulos por la categoría "Desconocido"
        df[columna] = df[columna].fillna("Desconocido")
        #Limpiar espacios
        df[columna] = df[columna].str.strip()
        #Escritura homogenea
        df[columna] = df[columna].str.capitalize()
        #Regresar a tipo categórico
        df[columna] = df[columna].astype("category")

    return df

def detectar_categorias(df: pd.DataFrame):
    #Columnas categóricas
    categoricas = ["genero", "red_social_mas_usada","estado_emocional"]

    #Mostrar valores únicos
    for columna in categoricas:
        print(f"\nValores únicos de {columna}:")
        print(df[columna].unique())


if __name__ == "__main__":
    df = pd.read_csv("datos_redes_sociales.csv", dtype=str)
    df = acomodar_datos(df)
    df = trasnformacion_datos(df)
    total_nulos = detectar_nulos(df)
    if total_nulos > 0:
        df = reemplazar_nulos(df)
    detectar_categorias(df)

    df.to_csv("datos_redes_sociales_limpios.csv", index=False)
