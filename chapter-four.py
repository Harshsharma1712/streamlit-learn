import streamlit as st
import pandas as pd

st.title("Chai Sales DashBoard")

file = st.file_uploader("Upload your csv file", type=["csv"])

if file:
    df = pd.read_csv(file)
    st.subheader("Data Preview")
    st.dataframe(df)

if file:
    st.subheader("Summary Stats")
    st.write(df.describe())

if file:
    cities = cities = df["City"].unique()
    selected_city = st.selectbox("Fiter by cities", cities)
    filtered_data = df[df["City"] == selected_city]
    st.dataframe(filtered_data)
