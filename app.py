import streamlit as st
from datetime import date

# Configuration de la page
st.set_page_config(page_title="Mon Espace Éducation", page_icon="🎓")

# --- STYLE PERSONNALISÉ (CSS) ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 20px; border: 1px solid #ff4b4b; }
    .card {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- MENU LATÉRAL (Inspiré de votre 1ère image) ---
with st.sidebar:
    st.image("https://via.placeholder.com/100", caption="James POTTER")
    st.title("Mon Espace Famille")
    
    menu = st.radio(
        "Navigation",
        ["Tableau de bord", "Révisions (Fiches)", "Quiz du jour", "Planning & Évals", "Orientation"]
    )
    
    st.divider()
    if st.button("Déconnexion"):
        st.write("Sortie...")

# --- LOGIQUE DES PAGES ---

if menu == "Tableau de bord":
    st.header("Réussis ton année ! 🚀")
    st.info("L'app de révision n°1 - Boostez votre moyenne de +3 pts")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Objectif Hebdo", value="8 min", delta="Cible: 1h30")
    with col2:
        st.metric(label="Flammes 🔥", value="6 jours")

elif menu == "Révisions (Fiches)":
    st.header("Tes Fiches 'Essentiels' 📚")
    
    tab1, tab2 = st.tabs(["Matières", "Nomad'IA (Scanner)"])
    
    with tab1:
        cols = st.columns(2)
        subjects = ["La Matière (Physique)", "L'Énergie Solaire", "La Mondialisation", "Français: Figures de style"]
        for i, sub in enumerate(subjects):
            with cols[i % 2]:
                st.markdown(f"<div class='card'><b>{sub}</b><br>📄 150 fiches dispos</div>", unsafe_allow_html=True)
                st.button(f"Ouvrir {i}", key=f"btn_{i}")

    with tab2:
        st.subheader("Génère ton contenu avec l'IA")
        uploaded_file = st.file_uploader("Prends une photo de ton cours", type=['png', 'jpg'])
        if uploaded_file:
            st.success("Analyse de l'image par Nomad'IA en cours...")

elif menu == "Quiz du jour":
    st.header("Teste-toi ! 🧠")
    st.write("Question 4/5")
    
    st.markdown("> **Quand Fernand de Magellan a-t-il réalisé le premier tour du monde ?**")
    reponse = st.radio("Choisissez la bonne date :", ["1451-1506", "1515-1547", "1519-1522", "1547-1559"])
    
    if st.button("Valider la réponse"):
        if reponse == "1519-1522":
            st.success("Bravo ! C'est la bonne réponse. +100 XP 🏆")
        else:
            st.error("Mauvaise réponse. Magellan est parti en 1519.")

elif menu == "Planning & Évals":
    st.header("Planifie tes évals 🗓️")
    
    with st.expander("Ajouter une évaluation", expanded=True):
        matiere = st.selectbox("Matière", ["Espagnol", "Géographie", "Maths"])
        date_eval = st.date_input("Date de l'examen", date.today())
        if st.button("Ajouter au planning"):
            st.toast(f"Éval de {matiere} ajoutée !")

    st.markdown(f"<div class='card'><b>🇪🇸 Espagnol</b><br>Chapitre 1: Art et Pouvoir<br>📅 {date_eval}</div>", unsafe_allow_html=True)

elif menu == "Orientation":
    st.header("Trouve ta voie... 🎓")
    st.text_input("Rechercher une école ou un métier")
    st.button("Passer le test d'orientation")
