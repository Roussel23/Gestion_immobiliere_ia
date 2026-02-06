import streamlit as st
import pickle
import numpy as np
import pandas as pd
st.title("🤖 Prédiction de la vente et de la location immobilière")

data = pd.read_csv("dataset_norm.csv")
# Chargement des modèles
model_vente = pickle.load(open("models/model1.pkl", "rb"))
model_location = pickle.load(open("models/model2.pkl", "rb"))


# Charger l’encodeur sauvegardé
le_property_type = pickle.load(open("models/label_encoder_property_type.pkl", "rb"))
le_residential = pickle.load(open("models/label_encoder_residential.pkl", "rb"))
le_listyear = pickle.load(open("models/scaler_listyear.pkl", "rb"))
le_sale_amount = pickle.load(open("models/scaler_saleamount.pkl", "rb"))
le_rent_month = pickle.load(open("models/scaler_rent_month.pkl", "rb"))
le_address = pickle.load(open("models/label_encoder_address.pkl", "rb"))
le_town = pickle.load(open("models/label_encoder_town.pkl", "rb"))

st.sidebar.header("Paramètres du bien")
# surface = st.sidebar.number_input("Surface (m²)", min_value=10, max_value=1000)
# pieces = st.sidebar.slider("Nombre de pièces", 1, 10, 3)
# propertyType = st.sidebar.selectbox("Type de properté", ["Apartments", "Commercial", "Condo","Four Family","Industrial","Public Utility","Residential","Single Family","Three Family","Two Family","Vacant Land"])
# residentialType = st.sidebar.selectbox("Type de residence", ["Condo","Four Family","Three Family","Two Family","Single Family"])
# listYear = st.sidebar.selectbox("Choix de l'année", ["2022","2021","2020","2019","2018","2017","2016","2015","2014","2013","2012","2011","2010","2009","2008","2007","2006","2005","2004","2003","2002","2001"])

# quartier = st.sidebar.selectbox("Quartier", ["Centre-ville", "Banlieue", "Périphérie"])

# Récupérer les villes originales
towns = list(le_town.classes_)
propertyTypes = list(le_property_type.classes_)
residentials = list(le_residential.classes_)
result = le_listyear.inverse_transform(data[["List Year"]])
listyears = list(np.unique(result))
addresses = list(le_address.classes_)


propertyType = st.sidebar.selectbox("Type de propriete", propertyTypes)
residentialType = st.sidebar.selectbox("Type de residence", residentials)
town = st.sidebar.selectbox("Ville", towns)
address = st.sidebar.selectbox("Adresse", addresses)
listYear = st.sidebar.selectbox("Annee", listyears)


# Transformer en code
if propertyType in le_town.classes_:
    propertyType_encoded = le_town.transform([propertyType])[0]
else:
    # gérer le cas inconnu, par exemple assigner -1 ou une valeur par défaut
    propertyType_encoded = -1

#propertyType_encoded = le_town.transform([propertyType])[0]
# residentialType_encoded = le_town.transform([residentialType])[0]
# town_encoded = le_town.transform([town])[0]
# address_encoded = le_town.transform([address])[0]
# listYear_encoded = le_town.transform([listYear])[0]
# Residential Type
if residentialType in le_town.classes_:
    residentialType_encoded = le_town.transform([residentialType])[0]
else:
    residentialType_encoded = -1  # valeur par défaut pour inconnu

# Town
if town in le_town.classes_:
    town_encoded = le_town.transform([town])[0]
else:
    town_encoded = -1

# Address
if address in le_town.classes_:
    address_encoded = le_town.transform([address])[0]
else:
    address_encoded = -1

# List Year
if listYear in le_town.classes_:
    listYear_encoded = le_town.transform([listYear])[0]
else:
    listYear_encoded = -1


if propertyType in le_town.classes_:
    propertyType_encoded = le_town.transform([propertyType])[0]
else:
    # gérer le cas inconnu, par exemple assigner -1 ou une valeur par défaut
    propertyType_encoded = -1
if propertyType in le_town.classes_:
    propertyType_encoded = le_town.transform([propertyType])[0]
else:
    # gérer le cas inconnu, par exemple assigner -1 ou une valeur par défaut
    propertyType_encoded = -1


# Encodage simplifié
# quartier_map = {"Centre-ville": 0, "Banlieue": 1, "Périphérie": 2}
#features = np.array([[surface, pieces, quartier_map[quartier]]])

features = np.array([[listYear_encoded,town_encoded,address_encoded,propertyType_encoded,residentialType_encoded]])

if st.button("Prédire le prix de vente"):
    prix_vente = model_vente.predict(features)[0]
    prix_vente = le_sale_amount.inverse_transform(prix_vente)
    prix_vente = float(prix_vente)
    st.success(f"💰 Prix de vente estimé : {prix_vente:,.10f} $")

if st.button("Prédire le prix de location"):
    prix_location = model_location.predict(features)[0]
    prix_location = le_rent_month.inverse_transform(prix_location)
    prix_location = float(prix_location)
    st.info(f"🏡 Loyer estimé : {prix_location:,.10f} $/mois")
