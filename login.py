import streamlit as st
from supabase import create_client, Client

# Initialize Supabase client
url = "https://twgvijpfesktwemgcctu.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR3Z3ZpanBmZXNrdHdlbWdjY3R1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjAyMjMxMTMsImV4cCI6MjA3NTc5OTExM30.Nggv-TLkAc5chmXU5waJ7Oz0n2g22exvxSI_8tvII2Y"  # Replace this with your actual Supabase anon key

supabase: Client = create_client(url, key)

def load_css():
    css = """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap');
        html, body {
            font-family: 'Roboto', sans-serif;
            background-color: #f0f2f6;
            color: #333;
        }
        h1, .streamlit-container h1 {
            color: #0e76a8;
            font-weight: 700;
        }
        .stTextInput input, .stTextInput label {
            font-size: 16px;
        }
        .stButton>button {
            font-size: 16px;
            padding: 10px 24px;
            border-radius: 25px;
            background-color: #0e76a8;
            color: white;
        }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def login():
    load_css()
    st.markdown('<p class="header-style">   AUI START LINK</p>', unsafe_allow_html=True)
    st.header('Login')
    
    username = st.text_input("Username").lower()  # Ensure username is lowercase
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        # Query the Supabase database
        user_data = supabase.table("users").select("*").eq("username", username).execute()
        
        # Check if the user was found and verify password
        if user_data.data and user_data.data[0]['password'] == password:
            st.session_state['user'] = username
            st.session_state['user_type'] = user_data.data[0]['user_type']
            return 'welcome'
        else:
            st.error("Incorrect Username/Password")
    
    if st.button("New ? Sign Up"):
        return 'signup'
    
    return 'login'
