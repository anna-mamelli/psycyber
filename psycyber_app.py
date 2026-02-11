import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --- Configuration de la page ---
st.set_page_config(page_title="Psycyber Profiler", page_icon="🛡️")

# --- Logique Neuropsychologique ---
def analyser_psycyber(texte):
    # Dictionnaire enrichi pour ton expertise
    mots_cles = {
        "Ouverture": ["découvrir", "apprendre", "nouveau", "idées", "imaginer", "curiosité", "test"],
        "Conscience": ["organiser", "détail", "règle", "efficace", "devoir", "procédure", "vérifier"],
        "Extraversion": ["amis", "fête", "partager", "groupe", "énergie", "public", "réseau"],
        "Agréabilité": ["aider", "empathie", "confiance", "ensemble", "pardon", "collaboration"],
        "Névrosisme": ["peur", "stress", "inquiet", "anxiété", "doute", "alerte", "danger"]
    }
    
    scores = {trait: 0 for trait in mots_cles}
    texte = texte.lower()
    
    for trait, mots in mots_cles.items():
        for mot in mots:
            scores[trait] += texte.count(mot)
    return scores

# --- Interface Streamlit ---
st.title("🛡️ Projet Psycyber")
st.subheader("Analyse de vulnérabilité cognitive & Ingénierie Sociale")

st.markdown("""
    Bienvenue dans l'outil **Psycyber**. En tant que neuropsychologue, ce projet me permet de 
    quantifier les traits de personnalité d'un sujet afin de prédire ses points faibles face 
    à des cyber-attaques basées sur la manipulation humaine.
""")

# Champ de saisie
user_text = st.text_area("Collez un échantillon de texte (email, post, message) :", height=200)

if st.button("Lancer l'audit Psycyber"):
    if user_text:
        scores = analyser_psycyber(user_text)
        
        # Création des colonnes pour le rendu visuel
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.write("### Scores OCEAN")
            df = pd.DataFrame(list(scores.items()), columns=['Trait', 'Points'])
            st.dataframe(df, hide_index=True)

        with col2:
            st.write("### Profil Graphique")
            fig, ax = plt.subplots(figsize=(5, 3))
            ax.bar(scores.keys(), scores.values(), color='#2E86C1')
            plt.xticks(rotation=45)
            st.pyplot(fig)

        st.divider()

        # Analyse des risques Cyber
        trait_dominant = max(scores, key=scores.get)
        
        if scores[trait_dominant] > 0:
            st.error(f"### Vecteur d'attaque prioritaire : {trait_dominant}")
            
            conseils = {
                "Ouverture": "**Risque : Baiting.** L'attaquant peut proposer un accès à un outil innovant ou une information exclusive pour vous inciter à cliquer.",
                "Conscience": "**Risque : Pretexting administratif.** Vous êtes sensible aux messages imitant une autorité exigeant le respect d'une procédure de sécurité.",
                "Extraversion": "**Risque : Ingénierie sociale directe.** Attention aux approches amicales sur LinkedIn ou par téléphone visant à obtenir des informations internes.",
                "Agréabilité": "**Risque : Quid Pro Quo.** On pourrait vous demander un 'petit service' ou de l'aide pour résoudre un problème fictif.",
                "Névrosisme": "**Risque : Scareware.** L'attaquant utilisera la peur (menace de perte de données ou de sanctions) pour paralyser votre jugement."
            }
            st.write(conseils[trait_dominant])
        else:
            st.warning("Analyse impossible : le texte ne contient pas assez de marqueurs comportementaux.")

    else:
        st.info("Veuillez entrer un texte pour démarrer l'analyse.")