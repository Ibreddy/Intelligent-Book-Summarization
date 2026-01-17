
import streamlit as st
from auth import login, register

def auth_page():
    st.title("Intelligent Book Summarization")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        st.title("🔐 Login")
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        if st.button("Login"):
            if login(u, p):
                st.session_state.logged_in = True
                st.session_state.username = u
                st.rerun()
            else:
                st.error("Invalid credentials")

    with tab2:
        st.title("🔐 Register")
        u = st.text_input("New Username")
        p = st.text_input("New Password", type="password")
        if st.button("Register"):
            if register(u, p):
                st.success("Registered successfully")
            else:
                st.error("User already exists")
