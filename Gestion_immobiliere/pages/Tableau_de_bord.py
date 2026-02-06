import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(layout="wide")

st.title("📈 Tableau de bord professionnel – Analyse du Marché Immobilier")

# Charger les données
data = pd.read_csv("Real_Estate_Sales_2001-2022_GL_clean.csv")

# ============================
#      KPIs du marché
# ============================
st.subheader("📊 Indicateurs clés du marché")

col1, col2= st.columns(2)

with col1:
    st.metric("Prix moyen de vente", f"{data['Sale Amount'].mean():,.0f} $")

with col2:
    st.metric("Loyer moyen", f"{(data['rent_month']).mean():,.0f} $/mois")

col3, col4= st.columns(2)
with col3:
    grouped1 = data.groupby("Property Type")["rent_month"].mean().reset_index()
    st.write("Prix de location moyen par type de propriete")
    st.dataframe(grouped1)
    
with col4:
    grouped4 = data.groupby("Property Type")["Sale Amount"].mean().reset_index()
    st.write("Prix de vente moyen par type de propriete")
    st.dataframe(grouped4)
    
col5, col6= st.columns(2)
with col5:
    grouped2 = data.groupby("Residential Type")["rent_month"].mean().reset_index()
    st.write("Prix de location moyen par type de residence")
    st.dataframe(grouped2)
with col6:
    grouped5 = data.groupby("Residential Type")["Sale Amount"].mean().reset_index()
    st.write("Prix de vente moyen par type de residence")
    st.dataframe(grouped5)

col7, col8= st.columns(2)
with col7:
    grouped6 = data.groupby("Town")["rent_month"].mean().reset_index()
    st.write("Prix de location moyen par ville")
    st.dataframe(grouped6)
with col8:
    grouped7 = data.groupby("Town")["Sale Amount"].mean().reset_index()
    st.write("Prix de vente moyen par ville")
    st.dataframe(grouped7)
    
col9, col10= st.columns(2)
with col9:
    grouped6 = data.groupby("List Year")["rent_month"].mean().reset_index()
    st.write("Prix de location moyen par année")
    st.dataframe(grouped6)
with col10:
    grouped7 = data.groupby("List Year")["Sale Amount"].mean().reset_index()
    st.write("Prix de vente moyen par année")
    st.dataframe(grouped7)
# with col3:
#     grouped3 = data.groupby("property Type")["renth_month"].mean().reset_index
#     st.dataframe(grouped3)
    # st.metric("Prix de location moyenne par type de propriete", f"{data.groupby("property Type")["rent_month"].mean():.1f} m²")

col11 , col12= st.columns(2)
with col11:
    st.metric("Nombre de biens", len(data))


st.markdown("---")

# ============================
#   FILTRES DU TABLEAU DE BORD
# ============================

st.sidebar.header("Filtres du tableau de bord")

quartier_filter = st.sidebar.multiselect(
    "Quartiers :", 
    options=data["Town"].unique(),
    default=data["Town"].unique()
)

type_bien_filter = st.sidebar.multiselect(
    "Type de bien :", 
    options=data["Property Type"].unique(),
    default=data["Property Type"].unique()
)

type_residence_filter = st.sidebar.multiselect(
    "Type de bien :", 
    options=data["Residential Type"].unique(),
    default=data["Residential Type"].unique()
)

filtered = data[
    (data["Town"].isin(quartier_filter)) &
    (data["Property Type"].isin(type_bien_filter))&
    (data["Residential Type"].isin(type_residence_filter))
]

# ============================
#       GRAPHIQUES
# ============================

st.subheader("📉 Analyse visuelle")

# ---- Colonne 1 : Histogramme & distribution
colA2, colB2,colC2 = st.columns([3,3,3])

with colA2:
    st.markdown("### Distribution des prix de vente")
    fig1 = px.histogram(
        filtered, 
        x="Sale Amount",
        nbins=30,
        marginal="box",
        title="Distribution du prix de vente",
    )
    st.plotly_chart(fig1, use_container_width=True)

with colB2:
    st.markdown("### Prix moyen par quartier")
    price_quartier = filtered.groupby("Town")["Sale Amount"].mean().sort_values()
    fig2 = px.bar(
        price_quartier, 
        orientation="h",
        title="Prix moyen par quartier",
        labels={"value": "Prix moyen ($)", "quartier": "Quartier"},
    )
    st.plotly_chart(fig2, use_container_width=True)
with colC2:
    st.markdown("### Prix moyen par type de residence")
    price_residence = filtered.groupby("Residential Type")["Sale Amount"].mean().sort_values()
    fig2 = px.bar(
        price_residence, 
        orientation="h",
        title="Prix moyen par quartier",
        labels={"value": "Prix moyen ($)", "Residence": "Quartier"},
    )
    st.plotly_chart(fig2, use_container_width=True)
st.markdown("---")


# ---- Colonne 2 : Histogramme & distribution
colA, colB,colC = st.columns([3,3,3])

with colA:
    st.markdown("### Distribution des prix de location")
    fig1 = px.histogram(
        filtered, 
        x="rent_month",
        nbins=30,
        marginal="box",
        title="Distribution du prix de locatiion",
    )
    st.plotly_chart(fig1, use_container_width=True)

with colB:
    st.markdown("### Prix moyen par quartier")
    price_quartier = filtered.groupby("Town")["rent_month"].mean().sort_values()
    fig2 = px.bar(
        price_quartier, 
        orientation="h",
        title="Prix moyen par quartier",
        labels={"value": "Prix moyen ($)", "quartier": "Quartier"},
    )
    st.plotly_chart(fig2, use_container_width=True)
with colC:
    st.markdown("### Prix moyen par type de residence")
    price_residence = filtered.groupby("Residential Type")["rent_month"].mean().sort_values()
    fig2 = px.bar(
        price_residence, 
        orientation="h",
        title="Prix moyen par quartier",
        labels={"value": "Prix moyen ($)", "Residence": "Quartier"},
    )
    st.plotly_chart(fig2, use_container_width=True)
st.markdown("---")


# ============================
#      CARTE CHOROPLETHE
# ============================

st.subheader("🗺️ Carte du marché immobilier")

if {"List Year"}.issubset(data.columns):

    fig_map = px.scatter_mapbox(
        filtered,
        lat="List Year",
        lon="List Year",
        color="Sale Amount",
        size="List Year",
        hover_data=["Sale Amount", "rent_month", "List Year"],
        zoom=11,
        mapbox_style="open-street-map",
        title="Carte interactive des biens",
    )
    st.plotly_chart(fig_map, use_container_width=True)

else:
    st.warning("⚠️ Les colonnes latitude et longitude sont absentes du dataset.")


st.markdown("---")

# ============================
#       GRAPHIQUE DE TENDANCE
# ============================

st.subheader("📈 Tendances du marché")

if "List Year" in data.columns:

    trend = filtered.groupby("List Year")[["Sale Amount", "rent_month"]].mean()

    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=trend.index, y=trend["Sale Amount"],
                              mode="lines+markers",
                              name="Prix moyen vente"))
    fig3.add_trace(go.Scatter(x=trend.index, y=trend["rent_month"],
                              mode="lines+markers",
                              name="Loyer moyen"))

    fig3.update_layout(title="Évolution annuelle du marché immobilier",
                       xaxis_title="Année",
                       yaxis_title="Valeur")

    st.plotly_chart(fig3, use_container_width=True)

else:
    st.info("📅 Aucune colonne 'annee' détectée pour afficher les tendances.")

