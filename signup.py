import streamlit as st


def signup(client):
    with st.form("register", clear_on_submit=True):
        name = st.text_input("Display name", max_chars=60).strip()
        email = st.text_input("Email").strip()
        password = st.text_input("Password", type="password")
        interest = st.radio("I am interested in", ["Student projects", "Investing"])
        submit = st.form_submit_button("Create account")
    if submit:
        if not name or not email or len(password) < 12:
            st.warning("Enter your name, email and a password of at least 12 characters.")
            return
        try:
            result = client.auth.sign_up({
                "email": email, "password": password,
                "options": {"data": {"display_name": name, "interest": interest}},
            })
        except Exception:
            st.error("Registration could not be completed. Try again later.")
            return
        if result.session:
            st.rerun()
        else:
            st.info("Check your email for a confirmation link before signing in.")
