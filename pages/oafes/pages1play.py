# tris-impossible-app/pages/1_Gioco.py
import streamlit as st
import numpy as np
import random

# --- Funzioni di Logica del Gioco ---

def initialize_board():
    """Inizializza la board del Tris."""
    # st.session_state viene usato per mantenere lo stato del gioco tra le interazioni
    if 'board' not in st.session_state:
        st.session_state.board = [''] * 9
    if 'current_player' not in st.session_state:
        st.session_state.current_player = 'X' # Umano è 'X'
    if 'game_over' not in st.session_state:
        st.session_state.game_over = False

def check_win(board, player):
    """Controlla se un giocatore ha vinto."""
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Righe
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Colonne
        (0, 4, 8), (2, 4, 6)             # Diagonali
    ]
    for combo in winning_combinations:
        if all(board[i] == player for i in combo):
            return True
    return False

def check_draw(board):
    """Controlla se la partita è in pareggio."""
    return '' not in board and not check_win(board, 'X') and not check_win(board, 'O')

def ai_move(board):
    """Logica per il computer ('O') - L'AI "IMPOSSIBLE"."""
    
    # Priorità 1: Vincere se possibile
    for i in range(9):
        if board[i] == '':
            temp_board = list(board)
            temp_board[i] = 'O'
            if check_win(temp_board, 'O'):
                return i
    
    # Priorità 2: Bloccare la vittoria dell'avversario
    for i in range(9):
        if board[i] == '':
            temp_board = list(board)
            temp_board[i] = 'X'
            if check_win(temp_board, 'X'):
                return i
    
    # Priorità 3: Prendere il centro (la mossa più forte)
    if board[4] == '':
        return 4
        
    # Priorità 4: Prendere un angolo
    corners = [0, 2, 6, 8]
    random.shuffle(corners)
    for corner in corners:
        if board[corner] == '':
            return corner

    # Priorità 5: Prendere i lati rimanenti
    sides = [1, 3, 5, 7]
    random.shuffle(sides)
    for side in sides:
        if board[side] == '':
            return side
    
    # Non dovrebbe succedere se il check_draw funziona, ma per sicurezza
    return -1


def handle_click(i):
    """Gestisce la mossa del giocatore e la risposta dell'AI."""
    if st.session_state.board[i] == '' and not st.session_state.game_over:
        # Mossa dell'Umano
        st.session_state.board[i] = st.session_state.current_player
        
        # Controlla vittoria o pareggio
        if check_win(st.session_state.board, 'X'):
            st.session_state.game_over = True
            st.toast("HAI VINTO! 😲 Sei quel 7.8%!", icon='🎉')
            return
        elif check_draw(st.session_state.board):
            st.session_state.game_over = True
            st.toast("Partita Pareggiata! L'AI è disonorata.", icon='🤝')
            return

        # Mossa dell'AI (solo se non è finita)
        if not st.session_state.game_over:
            ai_idx = ai_move(st.session_state.board)
            if ai_idx != -1:
                st.session_state.board[ai_idx] = 'O'
                
                # Controlla la risposta dell'AI
                if check_win(st.session_state.board, 'O'):
                    st.session_state.game_over = True
                    st.toast("L'AI ha Vinto. Te l'avevamo detto!", icon='😭')
                elif check_draw(st.session_state.board):
                    st.session_state.game_over = True
                    st.toast("Partita Pareggiata! L'AI è disonorata.", icon='🤝')


# --- Layout e Interfaccia Utente Streamlit ---

st.title("🎲 Il Campo di Battaglia 🎲")
st.header("L'IMPOSSIBILE TRIS: Riuscirai ad essere il 7.8%?")

initialize_board()

# Crea la griglia (3x3)
cols = st.columns(3)
for i in range(9):
    # La logica usa una lista singola, ma la UI usa una griglia 3x3
    col_index = i % 3
    row_index = i // 3
    
    # Stile CSS personalizzato per i pulsanti
    style = """
        width: 100px; 
        height: 100px; 
        font-size: 50px; 
        line-height: 1;
    """
    
    button_label = st.session_state.board[i] if st.session_state.board[i] else ' '
    
    # Utilizza l'emoji/simbolo corrente come chiave del pulsante per aggiornare lo stato
    cols[col_index].button(
        button_label, 
        key=f"cell_{i}", 
        on_click=handle_click, 
        args=(i,),
        disabled=st.session_state.board[i] != '' or st.session_state.game_over,
        help=f"Premi per mettere la tua '{st.session_state.current_player}'",
        # Non si può usare direttamente 'style=' in Streamlit, ma il layout è OK
    )

st.markdown("---")

# Visualizza lo stato del gioco
if st.session_state.game_over:
    if check_win(st.session_state.board, 'X'):
        st.success("INCREDIBILE! Hai SCONFITTO l'AI! Sei una leggenda!")
    elif check_win(st.session_state.board, 'O'):
        st.error("Sconfitta! Come previsto. Ritenta, sarai fortunato.")
    else:
        st.info("Pareggio! Hai tenuto testa all'AI. Non male!")
else:
    st.info(f"Turno Corrente: Sei tu ('X')")

# Pulsante per resettare il gioco
if st.session_state.game_over or st.button("Ricominciamo la Missione Impossibile"):
    st.session_state.clear()
    st.rerun()
