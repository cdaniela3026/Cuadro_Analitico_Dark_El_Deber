import streamlit as st

def metric_card(container, label, value, help_text=None):
    with container:
        st.metric(label, value, help=help_text)
