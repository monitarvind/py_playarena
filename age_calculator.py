import streamlit as st
from datetime import date

st.title("Age Calculator")

dob = st.date_input("Select your Date of Birth")
st.write(f"You have entered: {dob}")

today = date.today()
age = (today - dob).days // 365

st.write(f"Your age is: {age}")
