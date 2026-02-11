import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --- Configuration de la page ---
st.set_page_config(page_title="Psycyber Profiler", page_icon="🛡️")

# --- Logique Neuropsychologique Étendue ---
def analyser_psycyber_complet(texte):
    # Dictionnaire des deux pôles pour chaque trait
    dictionnaire = {
        "Ouverture": {
            "Haut": ["découvrir", "innover", "curieux", "idées", "imaginer", "explorer"],
            "Bas": ["tradition", "habitude", "concret", "pratique", "connu", "familier"]
        },
        "Conscience": {
            "Haut": ["organiser", "détail", "règle", "devoir", "prévu", "vérifier"],
            "Bas": ["improviser", "flexible", "spontané", "rapide", "large", "souple"]
        },
        "Extraversion": {
            "Haut": ["amis", "fête", "partager", "groupe", "énergie", "public"],
            "Bas": ["calme", "seul", "privé", "réfléchi", "discret", "indépendant"]
        },
        "Agréabilité": {
            "Haut": ["aider", "empathie", "confiance", "ensemble", "pardon", "gentil"],
            "Bas": ["critique", "sceptique", "compétition", "exigeant", "direct", "ferme"]
        },
        "Névrosisme": {
            "Haut": ["peur", "stress", "inquiet", "anxiété", "doute", "alerte"],
            "Bas": ["calme", "stable", "confiant", "serein", "détendu", "résistant"]
        }
    }
    
    scores = {}
    texte = texte.lower()
    
    for trait, poles in dictionnaire.items():
        score_haut = sum(texte.count(mot) for mot in poles["Haut"])
        score_bas = sum(texte.count(mot) for mot in poles["Bas"])
        # Le score final est la différence : positif = pôle haut, négatif = pôle bas
        scores[trait] = score_haut - score_bas
        
    return scores

# --- Interface Streamlit ---
st.title("🛡️ Psycyber : Profiling à 360°")
st.subheader("Analyse de vulnérabilité cognitive & Ingénierie Sociale")

st.markdown("""
    Bienvenue dans l'outil **Psycyber**. En tant que neuropsychologue, ce projet me permet de 
    quantifier les traits de personnalité d'un sujet afin de prédire ses points faibles face 
    à des cyber-attaques basées sur la manipulation humaine.
""")


user_text = st.text_area("Collez un échantillon de texte (email, post, message) :", height=150)

if st.button("Lancer l'audit complet"):
    results = analyser_psycyber_complet(user_text)
    
    # Préparation des données pour le graphique
    df = pd.DataFrame(list(results.items()), columns=['Trait', 'Position sur le spectre'])
    
    # Graphique en barres horizontales centré sur 0
    fig, ax = plt.subplots()
    colors = ['red' if x < 0 else 'green' for x in df['Position sur le spectre']]
    ax.barh(df['Trait'], df['Position sur le spectre'], color=colors)
    ax.set_xlim(-10, 10) # Pour bien voir l'axe central
    ax.axvline(0, color='black', linewidth=1)
    st.pyplot(fig)

    # Analyse des vulnérabilités aux extrêmes
    st.divider()
    for trait, score in results.items():
        if score > 2:
            st.warning(f"🎯 **{trait} Élevé** : Sensible à la manipulation par l'émotion ou la nouveauté.")
        elif score < -2:
            st.info(f"🛡️ **{trait} Bas** : Plus résistant au phishing classique, mais attention à l'excès de méfiance ou à la rigidité.")