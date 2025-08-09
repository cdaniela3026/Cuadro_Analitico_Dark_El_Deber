import streamlit as st
from utils.formatting import metric_card
from utils.charts import time_series_line
import pandas as pd
from dotenv import load_dotenv
import os
from datetime import date, timedelta

load_dotenv()

st.set_page_config(page_title="Cuadro Analítico - El Deber", layout="wide", page_icon="📊")
st.title("📊 Cuadro Analítico - El Deber")
st.caption("MVP — Con datos de muestra. Conecta tus APIs cuando tengas tokens listos.")

# Sidebar filters
st.sidebar.header("Filtros")
org = st.sidebar.text_input("Medio", os.getenv("DEFAULT_ORG", "El Deber"))
date_from = st.sidebar.date_input("Desde", date.today() - timedelta(days=30))
date_to = st.sidebar.date_input("Hasta", date.today())

platforms = st.sidebar.multiselect(
    "Redes",
    options=["Facebook", "Instagram", "TikTok", "X", "YouTube", "Web"],
    default=["Facebook", "Instagram", "TikTok", "X", "YouTube", "Web"]
)

st.sidebar.markdown("---")
export = st.sidebar.button("⬇️ Exportar vista (PNG)")

# Sample data
posts_df = pd.read_csv("data/sample/sample_posts.csv", parse_dates=["date"])
web_df = pd.read_csv("data/sample/sample_web_metrics.csv", parse_dates=["date"])

mask = (posts_df["date"].dt.date >= date_from) & (posts_df["date"].dt.date <= date_to)
posts_df = posts_df[mask]

col1, col2, col3, col4 = st.columns(4)
metric_card(col1, "Publicaciones", int(posts_df["posts"].sum()), "Total de posts")
metric_card(col2, "Vistas", int(posts_df["views"].sum()), "Total views")
metric_card(col3, "Interacciones", int(posts_df["interactions"].sum()), "Likes+Comentarios+Compartidos")
eng_rate = (posts_df["interactions"].sum() / posts_df["views"].sum()) if posts_df["views"].sum() else 0
metric_card(col4, "Engagement rate", f"{eng_rate:.2%}", "Interacciones / Vistas")

st.markdown("### Evolución diaria de publicaciones")
ts = posts_df.groupby("date", as_index=False)["posts"].sum()
time_series_line(ts, x="date", y="posts", title="Posts por día")

st.markdown("### Por red")
by_platform = posts_df.groupby("platform", as_index=False)[["posts","views","interactions"]].sum()
st.dataframe(by_platform)

st.markdown("> Ve a **Pages** para ver cada red y el bloque web por separado → barra lateral izquierda.")

if export:
    st.experimental_rerun()
