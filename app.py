
import streamlit as st
from db import init_db
from auth_page import auth_page
from dashboard import dashboard

init_db()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    dashboard()
else:
    auth_page()
