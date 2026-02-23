import streamlit as st

st.title("Hello, Streamlit!")
st.write("This is a simple Streamlit app.")
st.sidebar.header("Sidebar")
st.navigation = st.sidebar.radio("Go to", ["Home", "About", "Contact"])