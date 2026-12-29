"""Juicebox HAR cleaner on Streamlit.

Shows index.html unchanged. The HAR is read and cleaned by JavaScript inside the
visitor's own browser and is never uploaded to Streamlit's server, which matters
because a raw HAR holds the Juicebox login.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Juicebox HAR cleaner", page_icon="🧹", layout="centered")
st.caption("The file is cleaned inside your browser. Nothing is uploaded to this server.")
components.html((Path(__file__).parent / "index.html").read_text(encoding="utf-8"), height=1400, scrolling=True)
