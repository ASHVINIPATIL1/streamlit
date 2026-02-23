import streamlit as st

st.title("Welcome to Streamlit!")

age = st.slider("Enter your age: ", 1, 100)

city = st.selectbox("Select city: ", ['Nashik', 'Pune','Dhule','Mumbai', 'Delhi'])

if st.button("Submit"):
    st.write(f"You are {age} years old and live in {city}.")