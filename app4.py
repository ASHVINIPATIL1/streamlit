import streamlit as st

st.title("Simple Chatbot!")

question = st.text_input("Ask a question: ")

if st.button("Get Answer"):
    st.write("You asked: ", question)
    st.write("Answer: Chatbot will reply soon.")