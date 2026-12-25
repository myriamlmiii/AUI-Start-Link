"""AUI Start Link directory. The default mode is entirely local."""
import os
import streamlit as st
from directory import demo_projects, get_projects, get_user, make_client
from login import login
from signup import signup
from welcome import welcome


def main():
    st.set_page_config(page_title="AUI Start Link", page_icon="🌱")
    st.title("AUI Start Link")
    if os.getenv("AUI_MODE", "demo") != "connected":
        st.info("Demo directory · fictional projects · no account needed")
        welcome(lambda: demo_projects())
        return

    if "client" not in st.session_state:
        try:
            st.session_state.client = make_client()
        except Exception:
            st.error("Check the project URL and publishable key.")
            return

    client = st.session_state.client
    user = get_user(client)
    if not user:
        page = st.radio("Account", ["Sign in", "Register"], horizontal=True)
        if page == "Sign in":
            login(client)
        else:
            signup(client)
        return

    if st.sidebar.button("Sign out"):
        try:
            client.auth.sign_out({"scope": "local"})
        except Exception:
            pass
        st.session_state.clear()
        st.rerun()
        return
    welcome(lambda: get_projects(client))


if __name__ == "__main__":
    main()
