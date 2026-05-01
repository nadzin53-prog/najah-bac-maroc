# app.py
# Application Najat - Bac Maroc pour Streamlit Cloud
# Lancer localement: streamlit run app.py
# Déployer sur: https://streamlit.app

import streamlit as st
import pandas as pd
import datetime
import random
from streamlit_option_menu import option_menu

# Configuration de la page
st.set_page_config(
    page_title="Najat - Bac Maroc",
    page_icon="📚",
    layout="mobile",
    initial_sidebar_state="collapsed"
)

# --- DONNÉES MOCKÉES ---
SUBJECTS_DATA = {
    "Mathématiques": {"moyenne": 12.5, "coefficient": 7, "progress": 65, "couleur": "#FF6B6B"},
    "Physique-Chimie": {"moyenne": 13.0, "coefficient": 6, "progress": 70, "couleur": "#4ECDC4"},
    "SVT": {"moyenne": 15.0, "coefficient": 6, "progress": 80, "couleur": "#45B7D1"},
    "Français": {"moyenne": 14.0, "coefficient": 4, "progress": 75, "couleur": "#96CEB4"},
    "Anglais": {"moyenne": 16.0, "coefficient": 3, "progress": 85, "couleur": "#FFEAA7"},
    "Philosophie": {"moyenne": 11.0, "coefficient": 4, "progress": 55, "couleur": "#DDA0DD"},
    "Histoire-Géo": {"moyenne": 15.0, "coefficient": 4, "progress": 72, "couleur": "#98D8C8"}
}

QUIZZES = [
    {"question": "Quand a eu lieu l'indépendance du Maroc ?",
     "options": ["1953", "1956", "1960", "1962"],
     "correct": 1,
     "explanation": "Le Maroc a retrouvé son indépendance le 2 mars 1956."},
    {"question": "La formule chimique de l'acide chlorhydrique est :",
     "options": ["H2SO4", "HCl", "HNO3", "CH3COOH"],
     "correct": 1,
     "explanation": "HCl est l'acide chlorhydrique."},
    {"question": "Quelle est la dérivée de f(x) = x² ?",
     "options": ["2x", "x²", "2x²", "x"],
     "correct": 0,
     "explanation": "La dérivée de x^n est n*x^(n-1), donc 2x."},
    {"question": "Quel océan baigne les côtes marocaines à l'ouest ?",
     "options": ["Méditerranée", "Atlantique", "Pacifique", "Indien"],
     "correct": 1,
     "explanation": "Le Maroc est bordé par l'Océan Atlantique à l'ouest et la Méditerranée au nord."},
    {"question": "Quelle est la capitale économique du Maroc ?",
     "options": ["Rabat", "Marrakech", "Fès", "Casablanca"],
     "correct": 3,
     "explanation": "Casablanca est la capitale économique et financière du Maroc."},
    {"question": "Lequel de ces écrivains est marocain ?",
     "options": ["Albert Camus", "Tahar Ben Jelloun", "Jean-Paul Sartre", "Marguerite Duras"],
     "correct": 1,
     "explanation": "Tahar Ben Jelloun est un écrivain marocain de renom international."}
]

SCHOOLS = [
    {"name": "EMI - École Mohammadia d'Ingénieurs", "domain": "Ingénierie", "min_avg": 14.5, "city": "Rabat", "type": "Grande École"},
    {"name": "ENCG - École Nationale de Commerce", "domain": "Commerce/Gestion", "min_avg": 14.0, "city": "Casablanca", "type": "Grande École"},
    {"name": "FST - Faculté des Sciences", "domain": "Sciences", "min_avg": 12.0, "city": "Plusieurs villes", "type": "Université"},
    {"name": "EST - École Supérieure de Technologie", "domain": "Techniques", "min_avg": 12.5, "city": "Plusieurs villes", "type": "Université"},
    {"name": "Faculté de Médecine", "domain": "Médecine", "min_avg": 16.0, "city": "Casablanca/Rabat", "type": "Université"},
    {"name": "EMINES - École des Mines", "domain": "Ingénierie", "min_avg": 15.0, "city": "Marrakech", "type": "Grande École"},
    {"name": "ISCAE - Institut Supérieur de Commerce", "domain": "Commerce", "min_avg": 14.0, "city": "Casablanca", "type": "Grande École"}
]

FICHES = [
    {"title": "Les nombres complexes", "subject": "Mathématiques", "description": "Cours complet + exercices types bac", "content": "🔢 **Définition**\nUn nombre complexe s'écrit z = a + ib où a et b sont réels.\n\n📌 **Forme algébrique**\n- Partie réelle: Re(z) = a\n- Partie imaginaire: Im(z) = b\n\n📌 **Conjugué**\nz̄ = a - ib\n\n📌 **Module**\n|z| = √(a² + b²)"},
    {"title": "La photosynthèse", "subject": "SVT", "description": "Processus, équation, facteurs influençant", "content": "🌿 **Définition**\nLa photosynthèse est le processus par lequel les plantes produisent leur matière organique.\n\n📌 **Équation bilan**\n6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂\n\n📌 **Facteurs influençant**\n- Lumière (intensité, durée)\n- Température\n- Concentration en CO₂"},
    {"title": "La Seconde Guerre mondiale", "subject": "Histoire", "description": "Contexte, dates clés, conséquences sur le Maroc", "content": "📅 **Dates clés**\n- 1939: Invasion de la Pologne\n- 1940: Défaite française\n- 1942: Débarquement allié au Maroc (Opération Torch)\n\n🇲🇦 **Conséquences pour le Maroc**\n- Présence américaine à Casablanca\n- Déclenchement du nationalisme marocain moderne"},
    {"title": "Les acides et bases", "subject": "Physique-Chimie", "description": "pH, indicateurs colorés, réactions", "content": "🧪 **Définition (Brønsted)**\n- Acide: donneur de proton H⁺\n- Base: accepteur de proton\n\n📌 **Échelle de pH**\n- pH < 7: acide\n- pH = 7: neutre\n- pH > 7: basique\n\n📌 **Indicateurs colorés**\n- BBT: jaune (acide) → bleu (basique)\n- Phénolphtaléine: incolore (acide) → rose (basique)"}
]

EVALUATIONS = [
    {"subject": "Mathématiques", "type": "Contrôle continu", "date": "2026-03-25", "time": "14:00"},
    {"subject": "Physique-Chimie", "type": "Épreuve régionale", "date": "2026-05-14", "time": "09:00"},
    {"subject": "Anglais", "type": "Épreuve nationale", "date": "2026-06-10", "time": "08:30"},
    {"subject": "Français", "type": "Épreuve nationale", "date": "2026-06-12", "time": "14:00"},
    {"subject": "Philosophie", "type": "Épreuve nationale", "date": "2026-06-15", "time": "08:00"}
]

# --- SESSION STATE INITIALIZATION ---
if 'user_name' not in st.session_state:
    st.session_state.user_name = "Fanny"
if 'user_xp' not in st.session_state:
    st.session_state.user_xp = 2450
if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = {}
if 'current_tab' not in st.session_state:
    st.session_state.current_tab = "home"

# --- FONCTIONS UTILITAIRES ---
def calculate_moyenne_generale():
    total = sum(data["moyenne"] * data["coefficient"] for data in SUBJECTS_DATA.values())
    coef_total = sum(data["coefficient"] for data in SUBJECTS_DATA.values())
    return round(total / coef_total, 1)

def show_progress_bar(percent, color="#4ECDC4"):
    return st.progress(percent/100)

def afficher_carte(titre, valeur, icone="📊", couleur="#4ECDC4"):
    st.markdown(f"""
    <div style="background:{couleur}20; padding:15px; border-radius:15px; text-align:center; margin:5px;">
        <div style="font-size:24px;">{icone}</div>
        <div style="font-size:28px; font-weight:bold;">{valeur}</div>
        <div style="font-size:14px; color:#666;">{titre}</div>
    </div>
    """, unsafe_allow_html=True)

# --- CSS POUR STYLE MOBILE ---
st.markdown("""
<style>
    /* Style mobile */
    .stApp {
        max-width: 500px;
        margin: 0 auto;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .main > div {
        background: white;
        border-radius: 25px 25px 0 0;
        padding: 20px;
        min-height: 100vh;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 12px 24px;
        font-weight: bold;
        width: 100%;
        margin: 5px 0;
    }
    .stButton > button:hover {
        transform: scale(0.98);
        opacity: 0.9;
    }
    div[data-testid="stHorizontalBlock"] {
        gap: 10px;
    }
    h1, h2, h3 {
        color: #333;
    }
    hr {
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# --- BARRE DE NAVIGATION ---
selected = option_menu(
    menu_title=None,
    options=["🏠 Accueil", "📊 Matières", "📅 Planning", "📝 Quiz", "📚 Fiches", "🎓 Orientation", "👤 Profil"],
    icons=["house", "graph-up", "calendar", "question-circle", "book", "compass", "person"],
    orientation="horizontal",
    default_index=0,
    styles={
        "container": {"padding": "0!important", "background-color": "white", "border-radius": "0"},
        "icon": {"color": "#667eea", "font-size": "18px"},
        "nav-link": {"font-size": "12px", "text-align": "center", "margin": "0px", "--hover-color": "#eee"},
        "nav-link-selected": {"background-color": "#667eea"},
    }
)

# --- ÉCRAN ACCUEIL ---
if selected == "🏠 Accueil":
    st.markdown(f"# 📚 Najat - Bac Maroc")
    st.markdown(f"### Bonjour {st.session_state.user_name} !")
    st.markdown(f"*On révise quoi aujourd'hui ?*")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        afficher_carte("XP Total", st.session_state.user_xp, "⭐", "#FFD700")
    with col2:
        afficher_carte("Moyenne", f"{calculate_moyenne_generale()}/20", "📈", "#4ECDC4")
    with col3:
        semaines_restantes = (datetime.date(2026, 6, 10) - datetime.date.today()).days
        afficher_carte("Jours avant Bac", max(0, semaines_restantes), "⏰", "#FF6B6B")
    
    st.markdown("---")
    
    if st.button("🎯 Quiz du jour +150 XP", use_container_width=True):
        st.session_state.quiz_score = 0
        st.session_state.quiz_answers = {}
        st.success("🎉 +150 XP ! Lance le quiz dans l'onglet Quiz !")
        st.session_state.user_xp += 150
    
    if st.button("📸 Révision avec IA", use_container_width=True):
        st.info("Prends en photo ta leçon → génération automatique de fiche et quiz")
    
    st.markdown("---")
    st.markdown("### 🎯 À toi de jouer !")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("📚 **Tes quiz**")
        st.markdown("💪 **Réussis ton année**")
    with col2:
        st.markdown("🎓 **Ton test d'orientation**")
        st.markdown("📍 **Trouve ta voie**")
    
    st.markdown("---")
    st.info("📰 **À la une** : Les inscriptions au bac 2026 commencent le 15 mars")

# --- ÉCRAN MATIÈRES ---
elif selected == "📊 Matières":
    st.markdown("## 📊 Mes résultats par matière")
    
    moy_generale = calculate_moyenne_generale()
    st.metric("Moyenne générale", f"{moy_generale}/20", 
              delta=f"{moy_generale - 12:.1f} points" if moy_generale > 12 else f"{moy_generale - 12:.1f} points")
    
    df = pd.DataFrame([
        {"Matière": subj, "Moyenne": data["moyenne"], "Coefficient": data["coefficient"], "Progression": f"{data['progress']}%"}
        for subj, data in SUBJECTS_DATA.items()
    ])
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("### 📈 Progression par matière")
    for subj, data in SUBJECTS_DATA.items():
        col1, col2 = st.columns([2, 3])
        with col1:
            st.markdown(f"**{subj}**\n{data['moyenne']}/20")
        with col2:
            st.progress(data['progress']/100)
    
    if st.button("📊 Voir statistiques détaillées"):
        st.session_state.show_stats = True
        st.markdown("#### 🎯 Matières à améliorer")
        faibles = [(subj, data["moyenne"]) for subj, data in SUBJECTS_DATA.items() if data["moyenne"] < 12]
        for subj, note in faibles:
            st.warning(f"⚠️ {subj}: {note}/20")

# --- ÉCRAN PLANNING ---
elif selected == "📅 Planning":
    st.markdown("## 📅 Mon planning")
    st.markdown(f"### {datetime.datetime.now().strftime('%B %Y')}")
    
    for eval_ in EVALUATIONS:
        date_eval = datetime.datetime.strptime(eval_["date"], "%Y-%m-%d").date()
        jours_restants = (date_eval - datetime.date.today()).days
        
        with st.container():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{eval_['subject']}** - {eval_['type']}")
                st.caption(f"📅 {eval_['date']} à {eval_['time']}")
            with col2:
                if jours_restants < 0:
                    st.markdown("✅ **Terminé**")
                elif jours_restants == 0:
                    st.markdown("🔴 **AUJOURD'HUI**")
                else:
                    st.markdown(f"⏰ J-{jours_restants}")
            
            if st.button(f"📖 Réviser {eval_['subject']}", key=f"reviser_{eval_['subject']}"):
                st.success(f"Révision planifiée pour {eval_['subject']}")
            st.markdown("---")
    
    if st.button("📅 Ajouter au calendrier Google"):
        st.info("Calendrier synchronisé avec succès")

# --- ÉCRAN QUIZ ---
elif selected == "📝 Quiz":
    st.markdown("## 📝 Quiz de révision")
    
    quiz_index = st.selectbox("Choisis un quiz", range(len(QUIZZES)), format_func=lambda x: f"Quiz {x+1}: {QUIZZES[x]['question'][:40]}...")
    quiz = QUIZZES[quiz_index]
    
    st.markdown(f"### {quiz['question']}")
    
    selected_option = st.radio("Choisis ta réponse :", quiz['options'], key=f"quiz_{quiz_index}")
    
    if st.button("✅ Valider ma réponse"):
        correct_index = quiz['options'][quiz['correct']]
        if selected_option == correct_index:
            st.session_state.quiz_score += 1
            st.success(f"✓ Correct ! {quiz['explanation']}")
        else:
            st.error(f"✗ Incorrect. La bonne réponse était : {correct_index}\n\n{quiz['explanation']}")
    
    # Progression du quiz
    if st.session_state.quiz_score > 0:
        st.markdown(f"**Score actuel:** {st.session_state.quiz_score} points")
    
    # Tous les quiz de révision
    st.markdown("---")
    st.markdown("### 📋 Tous les quiz disponibles")
    for idx, q in enumerate(QUIZZES):
        with st.expander(f"Quiz {idx+1}: {q['question'][:60]}..."):
            st.write(q['question'])
            for opt in q['options']:
                st.write(f"• {opt}")
            if st.button(f"Commencer ce quiz", key=f"start_{idx}"):
                st.info(f"Lance le quiz {idx+1} depuis le menu déroulant ci-dessus !")

# --- ÉCRAN FICHES ---
elif selected == "📚 Fiches":
    st.markdown("## 📚 Fiches essentielles")
    st.caption("+150 fiches déjà faites selon le programme marocain")
    
    for idx, fiche in enumerate(FICHES):
        with st.expander(f"📖 {fiche['title']} - {fiche['subject']}"):
            st.markdown(fiche['description'])
            st.markdown(fiche['content'])
            col1, col2 = st.columns(2)
            with col1:
                if st.button(f"📥 Télécharger PDF", key=f"dl_{idx}"):
                    st.success("Fiche téléchargée")
            with col2:
                if st.button(f"⭐ Ajouter aux favoris", key=f"fav_{idx}"):
                    st.success("Ajoutée aux favoris")
    
    if st.button("📚 Voir toutes les 150 fiches"):
        st.info("Bibliothèque complète : Mathématiques, SVT, PC, Histoire, Anglais, Philosophie")

# --- ÉCRAN ORIENTATION ---
elif selected == "🎓 Orientation":
    st.markdown("## 🎓 Trouve ta voie")
    st.markdown("### Écoles et universités au Maroc")
    
    filtre_type = st.selectbox("Filtrer par type", ["Toutes", "Grande École", "Université"])
    
    filtered_schools = [s for s in SCHOOLS if filtre_type == "Toutes" or s["type"] == filtre_type]
    
    for school in filtered_schools:
        with st.container():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{school['name']}**")
                st.caption(f"📍 {school['city']} | 📚 {school['domain']}")
            with col2:
                st.markdown(f"🎯 {school['min_avg']}/20")
            
            if st.button(f"En savoir plus", key=f"school_{school['name']}"):
                st.info(f"📌 Filière: {school['domain']}\n• Moyenne minimale: {school['min_avg']}/20\n• Ville: {school['city']}\n• Type: {school['type']}")
            st.markdown("---")
    
    st.markdown("### 🔍 Test d'orientation")
    if st.button("🎯 Lancer le test d'orientation"):
        st.info("Test de 20 questions pour découvrir la filière qui te correspond")

# --- ÉCRAN PROFIL ---
elif selected == "👤 Profil":
    st.markdown("## 👤 Mon profil")
    
    # Formulaire d'édition
    new_name = st.text_input("Nom d'utilisateur", st.session_state.user_name)
    if new_name != st.session_state.user_name:
        st.session_state.user_name = new_name
    
    filiere = st.selectbox("Filière", ["Sciences Mathématiques", "Sciences Physiques", "SVT", "Sciences Économiques", "Lettres"])
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("XP Total", st.session_state.user_xp)
    with col2:
        st.metric("Moyenne générale", f"{calculate_moyenne_generale()}/20")
    
    st.markdown("---")
    st.markdown("### 📊 Statistiques")
    st.metric("Temps de révision", "32 heures")
    st.metric("Fiches consultées", "45")
    st.metric("Quiz complétés", "12")
    st.metric("Classement", "342 / 15 000 étudiants")
    
    st.markdown("---")
    st.markdown("### 🎯 Objectifs personnels")
    
    objectifs = [
        "📈 Améliorer la moyenne en Maths (12.5 → 15)",
        "📚 Terminer 30 fiches ce mois",
        "🎯 Réussir l'épreuve de Physique avec 14/20 minimum"
    ]
    for obj in objectifs:
        st.checkbox(obj, value=False)

# --- FOOTER ---
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #999; font-size: 12px; padding: 20px;'>"
    "📱 Najat - Bac Maroc | L'app de révision n°1 | +3 points de moyenne ✨"
    "</div>",
    unsafe_allow_html=True
)