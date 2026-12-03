import pandas as pd
import streamlit as st
import plotly.express as px
from ped_proyectofinal_sql_carga import conectar


# consultar datos de SQL Server
def cargar_datos():
    consulta = """
    SELECT
        p.nombre_plataforma,
        a.minutos_uso_diario,
        a.emocion_dominante
    FROM actividad_red_social a
    INNER JOIN plataformas p
        ON a.id_plataforma = p.id_plataforma
    """

    conexion = conectar()

    try:
        datos = pd.read_sql_query(consulta, conexion)

    finally:
        conexion.close()

    return datos


# generar dashboard
def render():

    st.title("Análisis de emociones según el tiempo de uso")
    st.write(
        "Distribución de las emociones según el tiempo diario "
        "dedicado a las redes sociales."
    )

    st.divider()

    # cargar informacion
    try:
        datos = cargar_datos()

    except Exception as e:
        st.error("No fue posible conectar con la base de datos.")
        st.write(e)
        return

    if datos.empty:
        st.warning("No se encontraron registros en la base de datos.")
        return

    # filtrar por plataforma
    st.subheader("Filtro por plataforma")

    plataformas = ["Todas"] + sorted(
        datos["nombre_plataforma"].dropna().unique()
    )

    plataforma_seleccionada = st.selectbox(
        "Selecciona una plataforma:",
        plataformas
    )

    if plataforma_seleccionada != "Todas":
        datos = datos[
            datos["nombre_plataforma"] == plataforma_seleccionada
        ]

    if datos.empty:
        st.warning("No hay registros para la plataforma seleccionada.")
        return

    st.divider()

    # clasificar tiempo de uso
    datos["rango_tiempo"] = pd.cut(
        datos["minutos_uso_diario"],
        bins=[-float("inf"), 60, 120, 180, float("inf")],
        labels=[
            "Hasta 60 min",
            "Más de 60 a 120 min",
            "Más de 120 a 180 min",
            "Más de 180 min"
        ]
    )

    # estadisticas generales
    st.subheader("Estadísticas de los datos analizados")

    total_registros = len(datos)
    promedio_uso = datos["minutos_uso_diario"].mean()
    total_emociones = datos["emocion_dominante"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Registros analizados",
        total_registros
    )

    col2.metric(
        "Promedio de uso diario",
        f"{promedio_uso:.2f} min"
    )

    col3.metric(
        "Emociones identificadas",
        total_emociones
    )

    st.divider()

    # agrupar registros por rango y emocion
    datos_agrupados = (
        datos.groupby(
            ["rango_tiempo", "emocion_dominante"],
            observed=False
        )
        .size()
        .reset_index(name="cantidad")
    )

    # grafica de distribucion de emociones
    st.subheader("Distribución de emociones por tiempo de uso")

    grafica = px.bar(
        datos_agrupados,
        x="rango_tiempo",
        y="cantidad",
        color="emocion_dominante",
        barmode="group",
        labels={
            "rango_tiempo": "Tiempo diario de uso",
            "cantidad": "Cantidad de registros",
            "emocion_dominante": "Emoción"
        },
        category_orders={
            "rango_tiempo": [
                "Hasta 60 min",
                "Más de 60 a 120 min",
                "Más de 120 a 180 min",
                "Más de 180 min"
            ]
        }
    )

    grafica.update_layout(
        xaxis_title="Rangos de tiempo diario",
        yaxis_title="Cantidad de registros",
        legend_title="Emoción dominante"
    )

    st.plotly_chart(grafica, width="stretch")

    # tabla de distribucion
    st.subheader("Tabla de distribución de emociones")

    tabla = (
        datos.groupby(
            ["rango_tiempo", "emocion_dominante"],
            observed=False
        )
        .size()
        .unstack(fill_value=0)
    )

    # total de registros por rango
    tabla["Registros"] = tabla.sum(axis=1)

    # calcular distribucion porcentual de cada emocion
    emociones = tabla.drop(columns=["Registros"]).columns

    for emocion in emociones:
        tabla[emocion] = tabla.apply(
            lambda fila: (
                f"{fila[emocion]} "
                f"({fila[emocion] / fila['Registros'] * 100:.1f}%)"
                if fila["Registros"] > 0
                else "0 (0.0%)"
            ),
            axis=1
        )

    tabla = tabla.reset_index()

    tabla = tabla.rename(
        columns={
            "rango_tiempo": "Tiempo diario de uso"
        }
    )

    st.dataframe(
        tabla,
        hide_index=True,
        width="stretch"
    )

if __name__ == "__main__":
    render()
    # Alexei Garcia Escobar 951
