
import streamlit as st
from pdf_utils import extract_text
from summarizer import summarize, rouge
from db import get_conn

def dashboard():
    st.sidebar.title("📚 Menu")

    menu = st.sidebar.radio("Navigate", ["Upload Book", "My Books", "Previous Books"])

    st.sidebar.markdown("---")
    st.sidebar.subheader("👤 My Profile")
    st.sidebar.write(f"Username: {st.session_state.username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    if menu == "Upload Book":
        upload_book()

    elif menu == "My Books":
        my_books()

    elif menu == "Previous Books":
        my_books()

def upload_book():
    st.title("⬆️ Upload Book")

    file = st.file_uploader("Upload TXT or PDF", type=["txt","pdf"])

    if file:
        text = extract_text(file) if file.name.endswith(".pdf") else file.read().decode()
        summary = summarize(text)

        st.subheader("Summary")
        st.write(summary)

        st.subheader("ROUGE Score")
        st.json(rouge(text, summary))

        conn = get_conn()
        conn.execute(
            "INSERT INTO books (username, filename, summary) VALUES (?,?,?)",
            (st.session_state.username, file.name, summary)
        )
        conn.commit()
        conn.close()

def my_books():
    st.title("📖 My Books")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT filename, summary FROM books WHERE username=?",
                (st.session_state.username,))
    rows = cur.fetchall()
    conn.close()

    if not rows:
        st.info("No books uploaded yet.")
        return

    for f, s in rows:
        with st.expander(f):
            st.write(s)
