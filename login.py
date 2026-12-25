import streamlit as st


def login(client):
    with st.form("login", clear_on_submit=True):
        email = st.text_input("Email").strip()
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Sign in")
    if submit:
        try:
            result = client.auth.sign_in_with_password({"email": email, "password": password})
        except Exception:
            st.error("Sign-in failed. Check your email and password.")
            return
        if result.session:
            st.rerun()
