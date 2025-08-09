import streamlit as st
from utils.formatting import inject_css, card_metric
from utils.charts import time_series_line, bar_chart
from pathlib import Path
import pandas as pd
from datetime import date, timedelta

st.set_page_config(page_title="Cuadro Analítico - El Deber", layout="wide", page_icon="📊")
inject_css()

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "sample"
ASSETS_DIR = BASE_DIR / "assets"

# Header with logo + title
left, right = st.columns([1, 6])
with left:
    st.image(str(ASSETS_DIR / "logo_el_deber.png"), use_column_width=True)
with right:
    st.markdown("<h1 style='margin-top:0.2rem'>Cuadro Analítico - El Deber</h1>", unsafe_allow_html=True)
    st.caption("Dark + verde El Deber. Conecta APIs cuando tengas tokens.")

# Sidebar
st.sidebar.header("Filtros")
date_from = st.sidebar.date_input("Desde", date.today() - timedelta(days=30))
date_to = st.sidebar.date_input("Hasta", date.today())

# Data
posts_df = pd.read_csv(DATA_DIR / "sample_posts.csv", parse_dates=["date"])
mask = (posts_df["date"].dt.date >= date_from) & (posts_df["date"].dt.date <= date_to)
posts_df = posts_df[mask]

# Top metrics
c1, c2, c3, c4 = st.columns(4)
card_metric(c1, "Publicaciones", int(posts_df["posts"].sum()), "Total de posts")
card_metric(c2, "Vistas", int(posts_df["views"].sum()), "Total views")
card_metric(c3, "Interacciones", int(posts_df["interactions"].sum()), "Likes+Comentarios+Compartidos")
eng = (posts_df["interactions"].sum() / posts_df["views"].sum()) if posts_df["views"].sum() else 0
card_metric(c4, "Engagement rate", f"{eng:.2%}", "Interacciones / Vistas")

st.markdown("### Tendencia de publicaciones")
ts = posts_df.groupby("date", as_index=False)["posts"].sum()
time_series_line(ts, x="date", y="posts", title="Posts por día")

st.markdown("### Por red (últimos 30 días)")
by_platform = posts_df.groupby("platform", as_index=False)[["posts","views","interactions"]].sum()
bar_chart(by_platform, x="platform", y="views", title="Vistas por red")
st.dataframe(by_platform)
