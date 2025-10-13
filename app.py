import streamlit as st
from login import login
from signup import signup
from welcome import welcome

def main():
    if 'page' not in st.session_state:
        st.session_state['page'] = 'login'  # Default page

    if st.session_state['page'] == 'login':
        st.session_state['page'] = login()
    elif st.session_state['page'] == 'signup':
        st.session_state['page'] = signup()
    elif st.session_state['page'] == 'welcome':
        welcome()

    if 'user' not in st.session_state and st.session_state['page'] != 'signup':
        st.session_state['page'] = 'login'  # Ensure logged-out user does not access profile

if __name__ == "__main__":
    main()
