import pyodbc
import pandas as pd
# No sabes cual es tu driver? utiliza este print para averiguralo
# Colocalo justo abajo del if __name__ == "__main__":
# print(pyodbc.drivers())
BD = "base_redes_sociales"
ARCHIVO_CSV = "datos_redes_sociales_limpios.csv"
SERVER = ".\\SQLEXPRESS"
DRIVER = "{ODBC Driver 18 for SQL Server}"

def conectar():
    conexion = pyodbc.connect(
        f"DRIVER={DRIVER};"
        f"SERVER={SERVER};"
        f"DATABASE={BD};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return conexion


def insertar_datos():
    datos = pd.read_csv(ARCHIVO_CSV)

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        # insertar usuarios
        sql_usuarios = """
        INSERT INTO usuarios
        (id_usuario, edad, genero)
        VALUES (?,?,?)
        """

        usuarios = []

        for _, fila in datos.iterrows():
            usuarios.append((
                int(fila["id"]),
                int(fila["edad"]),
                fila["genero"]
            ))

        # conservar los IDs originales del CSV
        cursor.execute("SET IDENTITY_INSERT usuarios ON")
        cursor.executemany(sql_usuarios, usuarios)
        cursor.execute("SET IDENTITY_INSERT usuarios OFF")

        # insertar plataformas
        sql_plataformas = """
        INSERT INTO plataformas
        (nombre_plataforma)
        VALUES (?)
        """

        plataformas = []

        # obtener plataformas sin duplicados
        nombres_plataformas = datos["red_social_mas_usada"].drop_duplicates()

        for nombre in nombres_plataformas:
            plataformas.append((nombre,))

        cursor.executemany(sql_plataformas, plataformas)

        # obtener los IDs de las plataformas
        sql_consultar_plataformas = """
        SELECT id_plataforma, nombre_plataforma
        FROM plataformas
        """

        cursor.execute(sql_consultar_plataformas)

        resultado = cursor.fetchall()

        # crear relación entre nombre e ID de plataforma
        id_plataformas = {}

        for fila in resultado:
            id_plataformas[fila[1]] = fila[0]

        # insertar actividad en redes
        sql_actividad = """
        INSERT INTO actividad_red_social
        (
            id_usuario,
            id_plataforma,
            minutos_uso_diario,
            publicaciones_por_dia,
            likes_recibidos_por_dia,
            comentarios_recibidos_por_dia,
            mensajes_enviados_por_dia,
            emocion_dominante
        )
        VALUES (?,?,?,?,?,?,?,?)
        """

        actividades = []

        for _, fila in datos.iterrows():

            nombre_plataforma = fila["red_social_mas_usada"]

            actividades.append((
                int(fila["id"]),
                id_plataformas[nombre_plataforma],
                int(fila["tiempo_redes_minutos"]),
                int(fila["posts_al_dia"]),
                int(fila["likes_al_dia"]),
                int(fila["comentarios_al_dia"]),
                int(fila["mensajes_al_dia"]),
                fila["estado_emocional"]
            ))

        cursor.executemany(sql_actividad, actividades)

        # se confirman las inserciones
        conexion.commit()

        print("Datos insertados correctamente.")
        print("Usuarios:", len(usuarios))
        print("Plataformas:", len(plataformas))
        print("Actividades:", len(actividades))


    except Exception as e:

        # en caso de que haya algun error
        conexion.rollback()
        print("Error al insertar los datos:", e)
        raise e


    finally:

        # cerrar conexion
        cursor.close()
        conexion.close()


if __name__ == "__main__":
    insertar_datos()
    # Alexei Garcia Escobar 951
