from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Evaluasi Geometri Jalan Tambang", layout="wide")
st.markdown(
    "<style>.block-container{padding:3rem 0.5rem 0;max-width:100%}</style>",
    unsafe_allow_html=True,
)
st.iframe(Path(__file__).parent / "dashboard.html", height=900)
