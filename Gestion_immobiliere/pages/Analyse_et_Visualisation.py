import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Analyse et visualisation")

data = pd.read_csv("Real_Estate_Sales_2001-2022_GL_clean.csv")

option = st.selectbox("Choisissez une variable :", data.columns)
st.write("Distribution de :", option)

fig, ax = plt.subplots()
data[option].hist(ax=ax)
st.pyplot(fig)
