import streamlit as st
import pandas as pd

st.set_page_config(page_title="Instagram", layout="wide")

st.header("📸 Instagram")
st.caption("Conecta tus credenciales en `.env` y reemplace el uso de datos de muestra.")

df = pd.read_csv("data/sample/sample_posts.csv", parse_dates=["date"])
df = df[df["platform"] == "Instagram"]

col1, col2, col3 = st.columns(3)
col1.metric("Publicaciones", int(df["posts"].sum()))
col2.metric("Vistas", int(df["views"].sum()))
col3.metric("Interacciones", int(df["interactions"].sum()))

st.subheader("Tabla")
st.dataframe(df.sort_values("date", ascending=False))
