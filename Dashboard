import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Redes Sociales", layout="wide")
df = pd.read_csv("datos_redes_sociales_limpios.csv")

redes = st.sidebar.multiselect("Red Social", df["red_social_mas_usada"].unique(), default=df["red_social_mas_usada"].unique())
generos = st.sidebar.multiselect("Género", df["genero"].unique(), default=df["genero"].unique())
df = df[df["red_social_mas_usada"].isisn(redes) & df["genero"].isin(generos)]

if df.empty:
    st.warning("Sin datos para estos filtros.")
    st.stop()

st.title("Impacto de las Redes Sociales")
c1, c2, c3 = st.columns(3)
c1.metric("Usuarios", len(def))
c2.metric("Minutos/día", f"{df['tiempo_redes_minutos'].mean():.1f}")
c3.metric("Emoción común", df["estado_emocional"].mode()[0])

g1,g2 = st.columns(2)
g1.plotly_chart(px.box(df, x="estado_emocional", y="tiempo_redes_minutos", color="estado_emocional"), use_container_width=True)
g2.plotly_chart(px.histogram(df, x="red_social_mas_usada", color="estado_emocional", barmode="group"), use_container_width=True)
stream run app.py
