import pandas as pd
import streamlit as st
import plotly.express as px
from ped_proyectofinal_sql_carga import conectar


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

# colores por plataforma
colores_plataformas = {
    "instagram": "#E1306C",
    "twitter": "#000000",
    "x": "#000000",
    "facebook": "#1877F2",
    "linkedin": "#0A66C2",
    "snapchat": "#FFFC00",
    "telegram": "#26A5E4",
    "whatsapp": "#25D366",
}


def dashboard():
    st.title("Hábitos de publicación y mensajería")
    st.write(
        "¿Cómo varían los hábitos de publicación y mensajería entre grupos "
        "de edad según la red social que más utilizan?"
    )

    try:
        df = cargar()
    except Exception as error:
        st.error("No se pudieron consultar los datos en SQL Server.")
        st.write(error)
        return

    if df.empty:
        st.warning("No se encontraron registros en la base de datos.")
        return

    # filtrar por plataforma y genero
    st.subheader("Filtros")
    col1, col2 = st.columns(2)

    plataformas = sorted(df["nombre_plataforma"].dropna().unique())
    generos = sorted(df["genero"].dropna().unique())

    redes_seleccionadas = col1.multiselect(
        "Plataforma más usada",
        plataformas,
        default=plataformas,
        key="pregunta3_plataformas",
    )

    generos_seleccionados = col2.multiselect(
        "Género",
        generos,
        default=generos,
        key="pregunta3_generos",
    )

    df = df.loc[
        df["nombre_plataforma"].isin(redes_seleccionadas)
        & df["genero"].isin(generos_seleccionados)
    ].copy()

    if df.empty:
        st.info("No hay registros para esta selección. Revisa los filtros.")
        return

    # agrupar por edad
    df["Grupo de edad"] = pd.cut(
        df["edad"],
        bins=[0, 18, 25, 35, 45, float("inf")],
        labels=["Menos de 18", "18–24", "25–34", "35–44", "45 o más"],
        right=False,
    )

    df = df.dropna(subset=["Grupo de edad"])
    df = df.dropna(
        subset=["publicaciones_por_dia", "mensajes_enviados_por_dia"],
        how="all",
    )

    if df.empty:
        st.info("No hay datos de edad y actividad para esta selección.")
        return

    promedio_posts = df["publicaciones_por_dia"].mean()
    promedio_mensajes = df["mensajes_enviados_por_dia"].mean()

    col1, col2, col3 = st.columns(3)
    col1.metric("Usuarios analizados", df["id_usuario"].nunique())
    col2.metric(
        "Publicaciones por día",
        f"{promedio_posts:.1f}" if pd.notna(promedio_posts) else "Sin datos",
    )
    col3.metric(
        "Mensajes por día",
        f"{promedio_mensajes:.1f}" if pd.notna(promedio_mensajes) else "Sin datos",
    )

    st.divider()

    colores_actividad = {
        "Publicaciones": "#56B4E9",
        "Mensajes": "#E69F00",
    }

    t1, t2, t3 = st.tabs([
        "1. Hábitos por edad",
        "2. Comparación entre plataformas",
        "3. Publicar o enviar mensajes",
    ])

    with t1:
        st.subheader("Promedio diario por grupo de edad")
        st.caption(
            "Cada par de barras compara publicaciones y mensajes. Si seleccionas "
            "varias plataformas, aquí se muestran sus registros en conjunto."
        )

        resumen = (
            df.groupby("Grupo de edad", observed=True)
            .agg(
                Usuarios=("id_usuario", "nunique"),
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
            text_auto=".1f",
            color_discrete_map=colores_actividad,
            labels={"value": "Promedio diario", "variable": "Actividad"},
        )

        st.plotly_chart(grafica, width="stretch")
        st.dataframe(resumen.round(1), hide_index=True, width="stretch")

    with t2:
        st.subheader("Una misma edad, distintas plataformas")
        st.caption(
            "Lee una fila de izquierda a derecha para comparar el mismo grupo "
            "de edad entre las plataformas seleccionadas."
        )

        actividad = st.radio(
            "¿Qué promedio diario quieres comparar?",
            ["Publicaciones", "Mensajes"],
            horizontal=True,
            key="pregunta3_actividad",
        )

        columnas_actividad = {
            "Publicaciones": "publicaciones_por_dia",
            "Mensajes": "mensajes_enviados_por_dia",
        }

        tabla = df.pivot_table(
            index="Grupo de edad",
            columns="nombre_plataforma",
            values=columnas_actividad[actividad],
            aggfunc="mean",
            observed=True,
        )

        if tabla.empty:
            st.info("No hay datos de esta actividad para la selección.")
        else:
            mapa = px.imshow(
                tabla,
                text_auto=".1f",
                aspect="auto",
                color_continuous_scale="Blues",
                zmin=0,
                labels={
                    "x": "Plataforma más usada",
                    "y": "Grupo de edad",
                    "color": f"{actividad} por día",
                },
            )

            # identificar cada plataforma con su color
            etiquetas = []
            for plataforma in tabla.columns:
                color = colores_plataformas.get(plataforma.strip().lower(), "#888888")
                etiquetas.append(
                    f"<span style='color:{color}'>●</span> {plataforma}"
                )

            mapa.update_xaxes(
                tickmode="array",
                tickvals=tabla.columns.tolist(),
                ticktext=etiquetas,
            )

            st.plotly_chart(mapa, width="stretch")
            st.caption(
                "El número de cada celda es el promedio diario. Una celda vacía "
                "indica que faltan datos para esa combinación de edad y plataforma."
            )

    with t3:
        st.subheader("¿Qué proporción corresponde a cada actividad?")
        st.caption(
            "Cada barra representa el 100 % de las publicaciones y mensajes "
            "registrados para un grupo de edad. Pasa el cursor sobre cada "
            "segmento para ver también su promedio diario."
        )

        # comparar ambas actividades en los mismos registros
        completos = df.dropna(
            subset=["publicaciones_por_dia", "mensajes_enviados_por_dia"]
        )

        promedios = (
            completos.groupby("Grupo de edad", observed=True)
            .agg(
                Publicaciones=("publicaciones_por_dia", "mean"),
                Mensajes=("mensajes_enviados_por_dia", "mean"),
            )
            .reset_index()
        )

        promedios["Total"] = promedios["Publicaciones"] + promedios["Mensajes"]
        promedios = promedios.loc[promedios["Total"] > 0]

        if promedios.empty:
            st.info("No hay actividad suficiente para calcular porcentajes.")
        else:
            proporciones = promedios.melt(
                id_vars=["Grupo de edad", "Total"],
                value_vars=["Publicaciones", "Mensajes"],
                var_name="Actividad",
                value_name="Promedio diario",
            )

            proporciones["Porcentaje"] = (
                proporciones["Promedio diario"] / proporciones["Total"] * 100
            )

            grafica = px.bar(
                proporciones,
                x="Porcentaje",
                y="Grupo de edad",
                color="Actividad",
                orientation="h",
                barmode="stack",
                text="Porcentaje",
                color_discrete_map=colores_actividad,
                custom_data=["Actividad", "Promedio diario"],
            )

            grafica.update_traces(
                texttemplate="%{text:.1f}%",
                hovertemplate=(
                    "Grupo de edad: %{y}<br>"
                    "Actividad: %{customdata[0]}<br>"
                    "Promedio diario: %{customdata[1]:.1f}<br>"
                    "Proporción: %{x:.1f}%<extra></extra>"
                ),
            )
            grafica.update_xaxes(range=[0, 100], ticksuffix="%")

            st.plotly_chart(grafica, width="stretch")
            st.caption(
                "El porcentaje se calcula con los registros que tienen datos "
                "de ambas actividades."
            )


if __name__ == "__main__":
    dashboard()
