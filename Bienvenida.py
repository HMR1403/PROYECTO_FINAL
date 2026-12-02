import streamlit as st


st.set_page_config(
        page_title="Análisis de emociones y redes sociales",
        page_icon="📊",
        layout="wide"
    )

st.title("Uso de redes sociales y emociones")
st.write(
    "Proyecto final de la materia Programación para la Extracción de Datos.\nHecho por: \n"
    "Hector Malaga Rodriguez\n"
    "Kevin Alonso Mariscal Ramirez\n"
    "Alexei Garcia Escobar\n"
    "Juan Carlos Cortez Ornelas.\n"
    "Exploramos cómo se relacionan los hábitos de uso de redes sociales "
    "con las interacciones diarias y las emociones registradas."
)

st.subheader("¿De dónde vienen los datos?")
st.write(
    "El equipo obtuvo los registros mediante web scraping en Kaggle, "
    "los limpió con pandas y los almacenó en SQL Server. La base contiene "
    "tres tablas normalizadas que son:\n"
    "Usuarios\n"
    ", Plataformas\n"
    ", Actividad en redes sociales."
)

st.subheader("¿Cómo explorar los resultados?")
st.write(
    "Elige una de las tres secciones en la barra lateral que son los dashboards generados. "
    "Puedes comenzar donde gustes pero lo mejor es ir en secuencia (1, 2, 3),"
    " sientete libre de revisar todos los interactivos."
)

st.info(
    "¿Es tu primera ejecución? Entonces no veras nada, Desde el menú principal del proyecto,"
    " Extrae los datos con la opción 1 (o deja que actuen los que ya estan cargados), limpia el CSV "
    "con la opción 2 y carga los registros en SQL Server con la opción 3. "
)