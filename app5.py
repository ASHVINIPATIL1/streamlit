# import streamlit as st

# st.markdown("""
# <style>
#             .stButton > button{
#                 background-color: rgb(0, 123, 255);
#                 color: white;
#                 padding: 10px 20px;
#                 border: none;
#                 border-radius: 4px;
#                 cursor: pointer;
#             }


# """, unsafe_allow_html=True)

# st.title("Welcome to Streamlit!")

# age = st.slider("Enter your age: ", 1, 100)

# city = st.selectbox("Select city: ", ['Nashik', 'Pune','Dhule','Mumbai', 'Delhi'])

# if st.button("Submit"):
#     st.write(f"You are {age} years old and live in {city}.")

import streamlit as st

st.markdown("""
<style>
h1{
    color: rgb(0, 123, 255);
    text-align: center;
}

table {
    color: black;
    width: 50%;
    border-collapse: collapse;
    border: 5px solid black;
    background-color: lightgray;
    margin: auto;
}

th, td {
    border: 1px solid black;
    padding: 8px;
    text-align: center;
}

form {
    text-align: center;
    margin-top: 30px;
}

.container {
    color : black;
    width: 80%;
    margin: auto;
    background-color: darkgray;
    padding: 20px;
    border-radius: 10px;
}
input[type="text"], input[type="email"], input[type="password"] {
    width: 50%;
    padding: 10px;
    margin: 10px 0;
    border: 1px solid #ccc;
    border-radius: 10px;
    align-items: left;
}
</style>
<h1>APP</h1>
<div class="container">


<table>
<tr>
    <th>Name</th>
    <th>Age</th>
    <th>City</th>
</tr>
<tr>
    <td>Ashvini</td>
    <td>22</td>
    <td>Nashik</td>
</tr>
<tr>
    <td>Mayuri</td>
    <td>25</td>
    <td>Pune</td>   
</tr>
</table>

<br>

<form>
    Name: <input type="text" placeholder="Enter your name"><br><br>
    Email: <input type="email" placeholder="Enter your email"><br><br>
    Password: <input type="password" placeholder="Enter your password"><br><br>
    <input type="submit" value="Submit">
</form>
</div>
""", unsafe_allow_html=True)