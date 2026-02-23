import streamlit as st

st.title("Calculator App")

num1 = st.text_input("Enter first number: ")
num1 = int(num1)
num2 = st.text_input("Enter second number: ")
num2 = int(num2)


operation = st.selectbox("Select operation: ", ['Add', 'Subtract', 'Multiply', 'Divide'])

if st.button("Calculate"):
    if operation == 'Add':
        st.write(f"Result: {num1 + num2}")
    elif operation =='Subtract':
        st.write(f"Result: {num1 - num2}")
    elif operation == 'Multiply':
        st.write(f"Result: {num1 * num2}")   
    elif operation == 'Divide':
        if num2 != 0:
            st.write(f"Result: {num1 / num2}")
        else:
            st.write("Error: Division by zero")