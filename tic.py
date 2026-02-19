import streamlit as st

# Initialize session state
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
if "current_player" not in st.session_state:
    st.session_state.current_player = "X"
if "winner" not in st.session_state:
    st.session_state.winner = None

# Function to check winner
def check_winner():
    b = st.session_state.board
    winning_combinations = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # cols
        [0,4,8], [2,4,6]            # diagonals
    ]
    
    for combo in winning_combinations:
        if b[combo[0]] == b[combo[1]] == b[combo[2]] != "":
            return b[combo[0]]
    
    if "" not in b:
        return "Draw"
    
    return None

# Function to handle move
def make_move(index):
    if st.session_state.board[index] == "" and st.session_state.winner is None:
        st.session_state.board[index] = st.session_state.current_player
        
        result = check_winner()
        if result:
            st.session_state.winner = result
        else:
            st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"

# Reset game
def reset_game():
    st.session_state.board = [""] * 9
    st.session_state.current_player = "X"
    st.session_state.winner = None

# UI
st.title("🎮 Tic Tac Toe")

# Display board
cols = st.columns(3)

for i in range(9):
    with cols[i % 3]:
        st.button(
            st.session_state.board[i] if st.session_state.board[i] else " ",
            key=i,
            on_click=make_move,
            args=(i,),
            use_container_width=True
        )

# Display status
if st.session_state.winner:
    if st.session_state.winner == "Draw":
        st.write("🤝 It's a Draw!")
    else:
        st.write(f"🏆 Player {st.session_state.winner} Wins!")
else:
    st.write(f"👉 Current Player: {st.session_state.current_player}")

# Reset button
st.button("🔄 Reset Game", on_click=reset_game)