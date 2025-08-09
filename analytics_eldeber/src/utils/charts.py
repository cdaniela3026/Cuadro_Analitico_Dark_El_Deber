import plotly.express as px
import streamlit as st

def time_series_line(df, x, y, title=""):
    fig = px.line(df, x=x, y=y, title=title)
    st.plotly_chart(fig, use_container_width=True)
