import pandas as pd
import streamlit as st
import plotly.express as px
from ped_proyectofinal_sql_carga import conectar


def cargar():
    query = """
    SELECT 
        u.id_usuario,
        u.edad,
        u.genero,
        p.nombre_plataforma,
        a.minutos_uso_diario,
        a.publicaciones_por_dia,
        a.likes_recibidos_por_dia,
        a.comentarios_recibidos_por_dia,
        a.mensajes_enviados_por_dia,
        a.emocion_dominante
    FROM actividad_red_social a
    INNER JOIN usuarios u ON a.id_usuario = u.id_usuario
    INNER JOIN plataformas p ON a.id_plataforma = p.id_plataforma
    """

    conexion = conectar()

    try:
        datos = pd.read_sql_query(query, conexion)

    finally:
        conexion.close()

    return datos

def dashboard():
    datos = cargar()

    redes = st.sidebar.multiselect(
        "Red Social",
        sorted(datos["nombre_plataforma"].unique()),
        default=sorted(datos["nombre_plataforma"].unique())
    )
    generos = st.sidebar.multiselect(
        "Género",
        sorted(datos["genero"].unique()),
        default=sorted(datos["genero"].unique())
    )

    datos = datos[datos["nombre_plataforma"].isin(redes) & datos["genero"].isin(generos)]

    if datos.empty:
        st.warning("Sin datos para estos filtros.")
        st.stop()

    st.title("Publicaciones y mensajes por grupo de edad")

    datos = datos.copy()
    datos["Grupo de edad"] = pd.cut(
        datos["edad"],
        bins=[0, 18, 25, 35, 45, float("inf")],
        labels=["Menos de 18", "18–24", "25–34", "35–44", "45 o más"],
        right=False,
    )

    resumen = (
        datos.groupby("Grupo de edad", observed=True)
        .agg(
            Publicaciones=("publicaciones_por_dia", "mean"),
            Mensajes=("mensajes_enviados_por_dia", "mean"),
        )
        .reset_index()
    )

    grafica = px.bar(
        resumen,
        x="Grupo de edad",
        y=["Publicaciones", "Mensajes"],
        barmode="group",
        labels={"value": "Promedio diario", "variable": "Actividad"},
    )

    st.plotly_chart(grafica, width="stretch")
    st.dataframe(resumen.round(1), hide_index=True)

if __name__ == "__main__":
    dashboard()
