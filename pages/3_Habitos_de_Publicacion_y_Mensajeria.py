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


#extra por si no sirve de respaldo
import pandas as pd
import streamlit as st
import plotly.express as px
from ped_proyectofinal_sql_carga import conectar

st.set_page_config(page_title="Redes Sociales y Emociones", layout="wide")

@st.cache_data
def cargar():
    q = """SELECT u.id_usuario, u.edad, u.genero, p.nombre_plataforma, a.minutos_uso_diario,
           a.publicaciones_por_dia, a.likes_recibidos_por_dia, a.comentarios_recibidos_por_dia,
           a.mensajes_enviados_por_dia, a.emocion_dominante
           FROM actividad_red_social a
           JOIN usuarios u ON a.id_usuario = u.id_usuario
           JOIN plataformas p ON a.id_plataforma = p.id_plataforma"""
    with conectar() as conn:
        return pd.read_sql_query(q, conn)

def dashboard():
    df = cargar()
    redes = st.sidebar.multiselect("Red", sorted(df["nombre_plataforma"].unique()), default=sorted(df["nombre_plataforma"].unique()))
    gens = st.sidebar.multiselect("Género", sorted(df["genero"].unique()), default=sorted(df["genero"].unique()))
    df = df[df["nombre_plataforma"].isin(redes) & df["genero"].isin(gens)].copy()
    if df.empty: st.warning("Sin datos."); st.stop()

    df["Edad"] = pd.cut(df["edad"], [0, 18, 25, 35, 45, 999], labels=["<18", "18–24", "25–34", "35–44", "45+"], right=False)
    st.title("📊 Análisis de Redes Sociales y Emociones")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Usuarios", len(df))
    c2.metric("Uso Diario", f"{df['minutos_uso_diario'].mean():.1f} min")
    c3.metric("Mensajes/Día", f"{df['mensajes_enviados_por_dia'].mean():.1f}")
    c4.metric("Emoción Top", df["emocion_dominante"].mode()[0])

    t1, t2, t3 = st.tabs(["1. Edad y Género", "2. Uso y Emociones", "3. Plataformas"])

    with t1:
        r1 = df.groupby("Edad", observed=True)[["publicaciones_por_dia", "mensajes_enviados_por_dia"]].mean().reset_index()
        st.plotly_chart(px.bar(r1, x="Edad", y=["publicaciones_por_dia", "mensajes_enviados_por_dia"], barmode="group", text_auto=".1f"), width="stretch")
        st.dataframe(r1.round(1), width="stretch", hide_index=True)

    with t2:
        r2 = df.groupby("emocion_dominante", observed=True).agg(Usuarios=("id_usuario", "count"), Minutos=("minutos_uso_diario", "mean")).reset_index()
        a, b = st.columns(2)
        a.plotly_chart(px.bar(r2, x="emocion_dominante", y="Minutos", color="emocion_dominante", text_auto=".1f"), width="stretch")
        b.plotly_chart(px.pie(r2, names="emocion_dominante", values="Usuarios", hole=0.4), width="stretch")
        st.plotly_chart(px.box(df, x="emocion_dominante", y="minutos_uso_diario", color="emocion_dominante"), width="stretch")

    with t3:
        r3 = df.groupby("nombre_plataforma", observed=True)[["likes_recibidos_por_dia", "comentarios_recibidos_por_dia", "mensajes_enviados_por_dia"]].mean().reset_index()
        st.plotly_chart(px.bar(r3, x="nombre_plataforma", y=["likes_recibidos_por_dia", "comentarios_recibidos_por_dia", "mensajes_enviados_por_dia"], barmode="group", text_auto=".1f"), width="stretch")
        st.plotly_chart(px.imshow(pd.crosstab(df["nombre_plataforma"], df["emocion_dominante"]), text_auto=True, aspect="auto"), width="stretch")

if __name__ == "__main__":
    dashboard()
