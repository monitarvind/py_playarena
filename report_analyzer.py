import streamlit as st
import pandas as pd

st.title("Document Analyzer... via Pandas")

file = st.file_uploader("Upload your CSV:", type=['csv'])

if file:
    df = pd.read_csv(file)
    st.write("#Data Analysis:")
    st.dataframe(df)

if file:
    st.subheader("Summary of the doc:")
    st.write(df.describe())