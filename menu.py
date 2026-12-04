import logging
import subprocess
import sys
import tkinter as tk
from tkinter import ttk
from pathlib import Path
import pandas as pd



# Como la funcion indica, crear el menu donde se recopilan todos los pasos, no indagaremos en tkinter
def crear_menu():
    ventana = tk.Tk()
    ventana.title("Proyecto Final Programación")
    ventana.geometry("400x400")

    tk.Label(
        ventana,
        text="Redes Sociales y Emociones",
        bg="blue",
        fg="white",
        font=("Segoe UI", 16, "bold"),
        pady=16
    ).pack(fill="x")

    estado = tk.StringVar(value="Selecciona una opción para empezar")

    # Función importante encargada de ejecutar los apartados solicitados, con comprobación de errores mientras vemos como se desarrolla el código
    def mostrar_estado(opcion):
        if opcion == "1. Extraer datos":
            from extraccion import extraer_datos

            estado.set("Extrayendo datos de Kaggle...")
            ventana.update_idletasks()

            try:
                extraer_datos()
            except Exception:
                logging.exception("Falló la extracción de datos")
                estado.set("Falló la extracción. Revisa la consola.")
            else:
                estado.set("Extracción completada, continue al siguiente paso.")
            return

        elif opcion == "2. Limpiar y transformar datos":
            from Nulos import trasnformacion_datos, acomodar_datos

            estado.set("Limpiando y normalizando datos...")
            ventana.update_idletasks()

            try:
                df = pd.read_csv("datos_redes_sociales.csv", dtype=str)
                df = acomodar_datos(df)
                df = trasnformacion_datos(df)
                df.to_csv("datos_redes_sociales_limpios.csv", index=False)

            except Exception:
                logging.exception("Falló la limpieza de datos")
                estado.set("Falló la limpieza. Revisa la consola.")
            else:
                estado.set("Limpieza completada, continue al siguiente paso.")
            return

        elif opcion == "3. Cargar en SQL Server":
            from ped_proyectofinal_sql_carga import insertar_datos

            estado.set("Cargando datos limpios a la base de datos...")
            ventana.update_idletasks()

            try:
                insertar_datos()

            except Exception:
                logging.exception("Falló la carga de datos")
                estado.set("Falló la carga. Revisa la consola.")
            else:
                estado.set("Carga completada, continue al siguiente paso.")
            return

        elif opcion == "4. Utilizar datos y ver dashboards":
            estado.set("Ejecutando los dashboards en streamlit...")
            ventana.update_idletasks()

            try:
                carpeta_proyecto = Path(__file__).resolve().parent
                subprocess.Popen(
                    [sys.executable, "-m", "streamlit", "run", "bienvenida.py"],
                    cwd=carpeta_proyecto,
                )
            except Exception:
                logging.exception("Fallo en la carga de los dashboards")
                estado.set("Fallo la carga. Revisa la consola.")
            else:
                estado.set("Ejecutando los dashboards en streamlit...")
            return

        else:
            print(estado.set(f"A caray, ¿comó llegaste aquí?\n"
                             f"Se supone que es imposible\n"
                             f"Debe de haber un error grave:\n"
                             f"{opcion}"))


    # Agregador de botones del menú
    def agregar_seccion(titulo, opciones):
        seccion = ttk.LabelFrame(ventana, text=titulo, padding=10)
        seccion.pack(fill="x", padx=20, pady=(12,0))

        for opcion in opciones:
            ttk.Button(
                seccion,
                text=opcion,
                command=lambda nombre=opcion: mostrar_estado(nombre),
            ).pack(fill="x",pady=3)

    # Opciones
    agregar_seccion("Proceso de datos", [
        "1. Extraer datos",
        "2. Limpiar y transformar datos",
        "3. Cargar en SQL Server",
        "4. Utilizar datos y ver dashboards",
    ])

    ttk.Label(ventana,textvariable=estado,wraplength=360).pack(pady=10, fill="x")
    ttk.Button(ventana,text="Salir",command=lambda: ventana.destroy()).pack()

    # Mantener ventana abierta
    ventana.mainloop()


if __name__ == '__main__':
    crear_menu()
    
