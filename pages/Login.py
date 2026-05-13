import streamlit as st

def render():

    st.title("🔐 Mangalore Bus App Login")

    st.markdown("Please login to continue")

    st.divider()

    USERS = {
        "alice": 1,
        "bob": 2,
        "charlie": 3
    }

    username = st.text_input("Username", placeholder="Enter your username")

    if st.button("Login", use_container_width=True):
        if username.lower() in USERS:
            st.session_state.logged_in = True
            st.session_state.user_id = USERS[username.lower()]
            st.session_state.username = username
            st.success(f"Welcome, {username} 👋")
            st.balloons()
        else:
            st.error("Invalid username")
