import streamlit as st

from panda import MOODS, panda_svg

st.set_page_config(page_title="Panda designer", page_icon="🐼")
st.title("🐼 Panda designer")

with st.sidebar:
    st.header("Customize")
    mood = st.radio("Mood", MOODS, format_func=str.title)
    blush = st.toggle("Rosy cheeks", value=True)
    bamboo = st.toggle("Bamboo snack", value=True)
    bg = st.color_picker("Background", "#e8f5e9")

svg = panda_svg(mood=mood, blush=blush, bamboo=bamboo, bg=bg)

st.html(f'<div style="text-align:center">{svg}</div>')
st.download_button("Download SVG", svg, file_name="panda.svg", mime="image/svg+xml")
