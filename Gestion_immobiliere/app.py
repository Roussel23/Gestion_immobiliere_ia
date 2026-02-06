import streamlit as st

st.set_page_config(
    page_title="Gestion immobilière - Prédiction de la vente et de la location",
    page_icon="🏘️",
    layout="wide",
)

st.title("🏘️ Gestion immobilière : vente et location")
st.markdown("""
Bienvenue sur la plateforme de **gestion immobilière intelligente**.  
Naviguez dans les différentes pages pour explorer, analyser et prédire les prix du marché immobilier.
""")

st.image("https://images.unsplash.com/photo-1560184897-67f4a6b92b58", use_container_width=True)
st.title("Signification des variables")

st.markdown("""
	List Year : Année durant laquelle la propriété a été enregistrée dans la liste fiscale ou dans les registres municipaux.

	Town : Ville où se trouve la propriété.

	Property Type: Le type de bien est destiné à être habité (maisons, appartements, villas…).

	Residential Type : Le nombre de famille que peut accueillir chaque propriete 

""")

st.title("Relation Variables / Target")
st.markdown("""
 
	rent_month : Le montant du loyer de la propriete par mois a test target  
	Sale Amount : Le montant de vente de la propriete

""")

