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
st.title("Los usuarios y las plataformas")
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

#Filtros
datos = df.copy()

redes = st.sidebar.multiselect(
    "Red Social",
    sorted(datos["red_social_mas_usada"].unique()),
    default=sorted(datos["red_social_mas_usada"].unique())
)

generos = st.sidebar.multiselect(
    "Género",
    sorted(datos["genero"].unique()),
    default=sorted(datos["genero"].unique())
)

df = datos[
    datos["red_social_mas_usada"].isin(redes) &
    datos["genero"].isin(generos)
]

if df.empty:
    st.warning("No hay registros con los filtros seleccionados.")
    st.stop()

#Comprobar que existan registros
if df.empty:

    st.warning("No hay registros con los filtros seleccionados.")
    st.stop()

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.metric("Total de usuarios", df["id"].nunique())
        st.caption("Cantidad total de usuarios registrados")

with col2:
    with st.container(border=True):
        st.metric("Edad promedio", round(df["edad"].mean(), 1))
        st.caption("Edad promedio de usuarios en plataformas")

with col3:
    with st.container(border=True):
        st.metric("Tiempo promedio en redes",
                  round(df["tiempo_redes_minutos"].mean(), 1))
        st.caption("Tiempo promedio en redes sociales.")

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
        st.caption("Instagram es la red social más utilizada "
                   "por los usuarios, seguida de Twitter y Facebook. "
                   "Por otro lado, Snapchat, Telegram y WhatsApp presentan "
                   "la menor cantidad de registros. Esto muestra que "
                   "existe una mayor preferencia por Instagram dentro "
                   "de la población analizada.")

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
        st.caption("Instagram es la plataforma en la que los usuarios pasan más tiempo, "
                   "con un promedio de aproximadamente 154 minutos diarios, "
                   "seguida de Snapchat y WhatsApp. LinkedIn presenta el menor "
                   "tiempo de uso. También se observa que una red social no "
                   "necesariamente debe tener muchos usuarios para presentar un"
                   " tiempo de uso elevado, como ocurre con Snapchat.")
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
        st.caption("El tiempo de uso de las redes sociales varía"
                   " dependiendo de la edad y el género de los usuarios. "
                   "Las mujeres presentan los picos más altos de uso, "
                   "especialmente a los 30 años, con aproximadamente 175 "
                   "minutos diarios. Sin embargo, no existe una tendencia "
                   "constante que indique que el tiempo de uso aumenta o "
                   "disminuye conforme avanza la edad.")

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
        st.caption("Se observa que las preferencias de redes sociales son "
                   "diferentes según el género. Las mujeres tienen una mayor"
                   " preferencia por Instagram, mientras que los hombres"
                   " prefieren Twitter y las personas no binarias utilizan"
                   " principalmente Facebook. Esto refleja que cada grupo "
                   "presenta distintos patrones de uso de las plataformas "
                   "digitales.")

st.divider()

st.subheader("Registros de usuarios")

st.dataframe(df)
