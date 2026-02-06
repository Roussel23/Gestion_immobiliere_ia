import streamlit as st
import pandas as pd

st.title("🏠 Exploration des données immobilières")

data = pd.read_csv("Real_Estate_Sales_2001-2022_GL.csv")

st.subheader("Aperçu du dataset")
st.dataframe(data.head())

st.subheader("Statistiques descriptives")
st.write(data.describe())

st.subheader("Valeurs manquantes")
st.write(data.isna().sum())
