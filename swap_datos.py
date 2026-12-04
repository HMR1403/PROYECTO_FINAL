import pandas as pd
import numpy as np

def acomodar_datos(df: pd.DataFrame): #cambiar nombre

    generos = ["Male", "Female", "Non-binary"]

    # Detectar géneros colocados en Edad
    filtro_edad = df.iloc[:, 1].isin(generos)

    # Detectar edades numéricas colocadas en Género
    filtro_genero = pd.to_numeric(df.iloc[:, 2], errors="coerce").notna()

    # Detectar las filas que tienen ambos datos cruzados
    filtro = filtro_edad & filtro_genero

    # Crear columna de apoyo
    df["ayudador_de_pibes"] = df.iloc[:, 1]

    # Guardar Edad temporalmente e intercambiar
    df.iloc[filtro.to_numpy(), 1] = df.iloc[filtro.to_numpy(), 2].values

    # Recuperar el género guardado en de apoyo
    df.iloc[filtro.to_numpy(), 2] = df.loc[filtro, "ayudador_de_pibes"].values

    # Eliminar columna de apoyo
    df = df.drop(columns=["ayudador_de_pibes"])
    return df #Despues de la correccion, devolvemos lo corregido
