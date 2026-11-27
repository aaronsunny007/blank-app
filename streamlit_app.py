import streamlit as st

from led_panda import c_array, led_svg
from panda import MOODS, panda_svg

st.set_page_config(page_title="Panda designer", page_icon="🐼")
st.title("🐼 Panda designer")

with st.sidebar:
    st.header("Customize")
    mood = st.radio("Mood", MOODS, format_func=str.title)
    blush = st.toggle("Rosy cheeks", value=True)
    bamboo = st.toggle("Bamboo snack", value=True)
    hat = st.toggle("Hat", value=True)
    bow = st.toggle("Bow tie", value=True)
    bg = st.color_picker("Background", "#e8f5e9")

svg = panda_svg(mood=mood, blush=blush, bamboo=bamboo, hat=hat, bow=bow, bg=bg)

big, led = st.tabs(["Panda", "16×16 LED display"])
with big:
    st.html(f'<div style="text-align:center">{svg}</div>')
    st.download_button("Download SVG", svg, file_name="panda.svg", mime="image/svg+xml")
with led:
    st.html(f'<div style="text-align:center">{led_svg(hat, bow, cell=20)}</div>')
    st.caption("Simulated 16×16 matrix. Copy the array below into your LED sketch.")
    st.code(c_array(hat, bow), language="c")
