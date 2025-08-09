import streamlit as st
import pandas as pd

st.set_page_config(page_title="Métricas Web", layout="wide")
st.header("🌐 Métricas Web")
st.caption("Datos de muestra; reemplazar por tu conector real (GA4, Matomo, etc.)")

df = pd.read_csv("data/sample/sample_web_metrics.csv", parse_dates=["date"])

col1, col2, col3 = st.columns(3)
col1.metric("Sesiones", int(df["sessions"].sum()))
col2.metric("Usuarios", int(df["users"].sum()))
col3.metric("Vistas de página", int(df["pageviews"].sum()))

st.subheader("Detalle diario")
st.dataframe(df.sort_values("date", ascending=False))
