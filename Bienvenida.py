import streamlit as st
from pathlib import Path


ruta_imagen = Path(__file__).resolve().parent / "imagenes" / "portada_redes.jpg"

st.set_page_config(
        page_title="Análisis de emociones y redes sociales",
        page_icon="📊",
        layout="wide"
    )

_, centro, _ = st.columns([1, 2, 1])
with centro:
    st.image(str(ruta_imagen), width="stretch")

st.title("Uso de redes sociales y emociones")

st.markdown("""
**¿Qué cuenta una hora en redes sociales sobre la persona que la pasa ahí?**
Dos personas pueden dedicar el mismo tiempo a sus redes y vivir esa hora
de maneras distintas. Una puede usarla para conversar por mensajes y la otra
para compartir publicaciones. Incluso entre quienes señalan la misma plataforma
como su favorita, los hábitos y las emociones que reportan pueden variar.

En este proyecto exploramos esas diferencias a través de tres preguntas.
Primero observamos qué plataformas destacan entre los usuarios y cuánto tiempo
dedican a las redes. Después comparamos las emociones que aparecen con mayor
frecuencia en distintos rangos de tiempo de uso. Por último, nos acercamos a
una actividad cotidiana: ¿cómo cambian las publicaciones y los mensajes diarios
entre grupos de edad que prefieren una misma red social?
""")

st.caption(
    "Proyecto final de Programación para la Extracción de Datos · "
    "Héctor Málaga Rodríguez, Kevin Alonso Mariscal Ramírez, "
    "Alexei García Escobar y Juan Carlos Cortez Ornelas."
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
