# tris-impossible-app/Home.py
import streamlit as st

# --- Configurazione della Pagina ---
st.set_page_config(
    page_title="Tris Impossibile",
    page_icon="🤖",
    layout="centered"
)

# --- Contenuto della Pagina Iniziale ---

st.markdown("# ❌⭕ TRIS IMPOSSIBLE ⭕❌")

st.image("https://images.unsplash.com/photo-1583098555845-6e06b744d57c", caption="Siete pronti alla sconfitta?", use_column_width=True)

st.markdown("""
### La Sfida Imbattibile!

Benvenuto, audace sfidante. Questo non è un semplice gioco del Tris.
È il **TRIS IMPOSSIBLE**, gestito da un'intelligenza artificiale
così avanzata da non aver mai subito una sconfitta.

Il tuo obiettivo non è vincere (sappiamo che non succederà), ma
semplicemente **non perdere troppo velocemente**.

> Secondo le nostre simulazioni, la probabilità statistica che tu riesca a
> vincere è del misero **7.8%**.
""")

st.markdown("---")

# Per andare alla pagina successiva, l'utente usa la barra laterale
st.info("Premi 'GIOCA!' nella barra laterale a sinistra per iniziare la tua missione quasi impossibile.")

# Nota: In Streamlit, la navigazione tra le pagine avviene tramite la barra laterale
# utilizzando i file nella cartella `pages`. Non c'è un "tasto fisico" per
# cambiare pagina come nelle app native. L'utente vedrà "Gioco" nella sidebar.

