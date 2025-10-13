import streamlit as st
from supabase import create_client, Client

# Initialize Supabase client
url = "https://twgvijpfesktwemgcctu.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR3Z3ZpanBmZXNrdHdlbWdjY3R1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjAyMjMxMTMsImV4cCI6MjA3NTc5OTExM30.Nggv-TLkAc5chmXU5waJ7Oz0n2g22exvxSI_8tvII2Y"  # Replace this with your actual Supabase anon key

supabase: Client = create_client(url, key)

def signup():
    st.title('Signup')
    new_username = st.text_input("Choose a Username", key="new_user").lower()  # Ensure username is lowercase
    new_lname = st.text_input("Please Enter Your Last Name", key="lname")
    new_fname = st.text_input("Please Enter Your First Name", key="fname")
    new_email = st.text_input("Please Enter Your Email", key="email") 
    new_password = st.text_input("Choose a Password", type="password", key="new_pwd")
    new_birthday = st.date_input("Enter Your Birthday", key="birthday")
    user_type = st.radio("Are you a Student or an Investor?", ("Student", "Investor"), key='user_type')

    funding = 0
    if user_type == "Investor":
        funding = st.number_input("Enter Your Funding Amount", min_value=0, format='%d', key='funding')

    if st.button("Signup"):
        user_data = {
            'username': new_username,  # Store username in lowercase
            'email': new_email,
            'password': new_password,
            'last_name': new_lname,
            'first_name': new_fname,
            'birthday': new_birthday.isoformat(),
            'user_type': user_type,
            'funding': funding
        }
        
        # Send data to Supabase
        response = supabase.table("users").insert(user_data).execute()
        st.success("User created successfully!")
        st.session_state['user'] = new_username
        return 'welcome'

    if st.button("Already Have an Account, Login In"):
        return 'login'
    
    return 'signup'
