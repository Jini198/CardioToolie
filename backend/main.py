import streamlit as st

st.set_page_config(
    page_title="CardioToolie",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ CardioToolie")

st.write("AI-Assisted Cardiovascular Signal Analysis")

st.success("CardioToolie Version 0.1")

uploaded_file = st.file_uploader(
    "Choose an ECG file",
    type=["csv", "adicht", "pdf", "png", "jpg", "jpeg"]
)

if uploaded_file:
    st.success(f"Loaded: {uploaded_file.name}")