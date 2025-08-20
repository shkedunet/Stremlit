import streamlit as st
import pandas as pd
st.title("Upload CSV Data")
data = st.file_uploader("Upload CSV File", type=["csv"])
if data is not None:
    df = pd.read_csv(data)
    st.write("Data Preview:")
    st.write(df.head())
    st.write(df.tail())
    st.write(df.describe())
