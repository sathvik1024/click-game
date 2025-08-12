import streamlit as st
import pathlib
import streamlit.components.v1 as components

st.set_page_config(page_title="Click Game", layout="wide")

html_file = pathlib.Path("click_game.html").read_text(encoding="utf-8")

# full width, higher height, scrolling enabled
components.html(
    f"<div style='width:100%'>{html_file}</div>",
    height=1000,
    scrolling=True
)
