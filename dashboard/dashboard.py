
import streamlit as st
import pandas as pd

st.title("Heart Disease Dataset Dashboard")

df = pd.read_csv("data/dataset.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Statistics")
st.write(df.describe())

st.subheader("Age Distribution")
st.bar_chart(df["age"].value_counts().sort_index())
