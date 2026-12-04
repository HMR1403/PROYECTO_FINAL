import pandas as pd
import streamlit as st
import plotly.express as px

from ped_proyectofinal_sql_carga import conectar


def cargar_datos():
    consulta = """
        SELECT
            u.id_usuario                  AS id,
            u.edad,
            u.genero,
            p.nombre_plataforma           AS red_social_mas_usada,
            a.minutos_uso_diario          AS tiempo_redes_minutos,
            a.publicaciones_por_dia       AS posts_al_dia,
            a.likes_recibidos_por_dia     AS likes_al_dia,
            a.comentarios_recibidos_por_dia AS comentarios_al_dia,
            a.mensajes_enviados_por_dia   AS mensajes_al_dia,
            a.emocion_dominante           AS estado_emocional
        FROM actividad_red_social AS a
        INNER JOIN usuarios AS u
            ON a.id_usuario = u.id_usuario
        INNER JOIN plataformas AS p
            ON a.id_plataforma = p.id_plataforma
    """

    conexion = conectar()
    try:
        return pd.read_sql_query(consulta, conexion)
    finally:
        conexion.close()


st.set_page_config(layout="wide")
st.title("Redes sociales y emociones")
st.write("Análisis del comportamiento de los usuarios")

try:
    df = cargar_datos()
except Exception as error:
    st.error("No se pudieron cargar los datos desde SQL Server.")
    st.write(error)
    st.stop()


if df.empty:
    st.warning("No se encontraron registros.")
    st.stop()

st.subheader("Filtros")
col1, col2, col3 = st.columns(3)
with col1:

    #Filtro por red social
    plataformas = ["Todas"] + sorted(df["red_social_mas_usada"].dropna().unique())

    plataforma_seleccionada = st.selectbox("Selecciona una red social:",plataformas)

with col2:

    #Filtro por género
    generos = ["Todos"] + sorted(df["genero"].dropna().unique())

    genero_seleccionado = st.selectbox("Selecciona un género:",generos)

with col3:

    #Filtro por edad
    edad_minima = int(df["edad"].min())
    edad_maxima = int(df["edad"].max())

    if edad_minima == edad_maxima:
        edad_seleccionada = (edad_minima, edad_maxima)
        st.write(f"Edad disponible: {edad_minima}")
    else:
        edad_seleccionada = st.slider(
            "Selecciona un rango de edad:",
            edad_minima,
            edad_maxima,
            (edad_minima, edad_maxima),
        )
if plataforma_seleccionada != "Todas":

    df = df[df["red_social_mas_usada"] == plataforma_seleccionada]

if genero_seleccionado != "Todos":

    df = df[df["genero"] == genero_seleccionado]

df = df[df["edad"].between(
    edad_seleccionada[0],
    edad_seleccionada[1]
)]

#Comprobar que existan registros
if df.empty:

    st.warning("No hay registros con los filtros seleccionados.")
    st.stop()

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.metric("Total de usuarios", df["id"].nunique())

with col2:
    with st.container(border=True):
        st.metric("Edad promedio", round(df["edad"].mean(), 1))

with col3:
    with st.container(border=True):
        st.metric("Tiempo promedio en redes",
                  round(df["tiempo_redes_minutos"].mean(), 1))

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        # Grafica 1
        redes = df.groupby("red_social_mas_usada",
            as_index=False).size().sort_values("size", ascending=False)

        fig_redes = px.bar(redes,
            x="red_social_mas_usada",
            y="size",
            title="Redes sociales más utilizadas",
                           color_discrete_map={
                                "Instagram": "#E1306C",
                                "Twitter": "#000000",
                                "X": "#000000",
                                "Facebook": "#1877F2",
                                "LinkedIn": "#0A66C2",
                                "Snapchat": "#FFFC00",
                                "Telegram": "#26A5E4",
                                "Whatsapp": "#25D366"},
            color="red_social_mas_usada")

        st.plotly_chart(fig_redes, width="stretch")

with col2:
    with st.container(border=True):
        # Grafica 2
        tiempo = df.groupby("red_social_mas_usada",as_index=False
).tiempo_redes_minutos.mean().sort_values("tiempo_redes_minutos", ascending=False)

        fig_tiempo = px.bar(tiempo,
            y="red_social_mas_usada",
            x="tiempo_redes_minutos",
            title="Tiempo promedio de uso por red social",
            color="red_social_mas_usada",
            color_discrete_map={
                                "Instagram": "#E1306C",
                                "Twitter": "#000000",
                                "X": "#000000",
                                "Facebook": "#1877F2",
                                "LinkedIn": "#0A66C2",
                                "Snapchat": "#FFFC00",
                                "Telegram": "#26A5E4",
                                "Whatsapp": "#25D366"},
            orientation="h")

        st.plotly_chart(fig_tiempo, width="stretch")
st.divider()

col1, col2 = st.columns(2)
with col1:
    with st.container(border=True):
        # Grafica 3
        edades = df.groupby(["edad", "genero"],as_index=False).tiempo_redes_minutos.mean()

        fig_edad = px.line(edades,
            x="edad",
            y="tiempo_redes_minutos",
            title="Tiempo promedio de uso por edad y género",
            color="genero",
            markers=True)

        st.plotly_chart(fig_edad, width="stretch")

with col2:
    with st.container(border=True):
        # Grafica 4
        preferencias = df.groupby(["red_social_mas_usada", "genero"],as_index=False).size()

        fig_preferencias = px.bar(preferencias,
            x="red_social_mas_usada",
            y="size",
            title="Preferencia de redes sociales por género",
            color="genero",
            barmode="group")
        st.plotly_chart(fig_preferencias, width="stretch")

st.divider()

st.subheader("Registros de usuarios")

st.dataframe(df)
