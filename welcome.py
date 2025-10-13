import streamlit as st
from supabase import create_client, Client

# Initialize Supabase client
url = "https://twgvijpfesktwemgcctu.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR3Z3ZpanBmZXNrdHdlbWdjY3R1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjAyMjMxMTMsImV4cCI6MjA3NTc5OTExM30.Nggv-TLkAc5chmXU5waJ7Oz0n2g22exvxSI_8tvII2Y"  # Replace this with your actual Supabase anon key

supabase: Client = create_client(url, key)

def load_css():
    css = """
    <style>
        body {
            font-family: 'Arial', sans-serif;
        }
        h1, h2, h3 {
            color: #0056b3;
        }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def welcome():
    load_css()
    col1, col2, col3 = st.columns([1,2,1])
    with col2:  # Center column for the logo
        st.image("https://i.imgur.com/DfBJ1cH.png", width=200)  # Adjust the logo size

    st.title("WELCOME TO AUI START LINK")
    st.markdown("The first incubator for AUI students, driven by innovation and entrepreneurship.")

    col1, col2 = st.columns(2)
    with col1:
        st.header("What We Offer ?")
        st.markdown("Detailed project guidance, funding opportunities, mentorship, and more.")
    with col2:
        st.header("Get Involved")
        st.markdown("Sign up today to start your journey or connect with investors ready to finance your ideas.")

    st.sidebar.header("About the Incubator")
    st.sidebar.markdown("""
    Founded by:<br>
    Meriem Lmoubariki<br>
    Aya Omraty<br><br>
    Contact: <a href="mailto:m.lmoubariki@aui.ma">m.lmoubariki@aui.ma</a>
    """, unsafe_allow_html=True)

    show_all_projects()

def show_all_projects():
    # Display all projects for everyone (students & investors)
    st.subheader("All Projects")

    # Sidebar filters
    with st.sidebar:
        min_funding = int(st.number_input('Minimum Funding', min_value=0, value=0, step=1000))
        max_funding = int(st.number_input('Maximum Funding', min_value=0, value=1000000, step=1000))
        field = st.selectbox('Project Field', ['All', 'Tech', 'Health', 'Education', 'Environment'])
        status = st.selectbox('Project Status', ['All', 'Active', 'Completed', 'Pending'])

        if st.button('Apply Filters'):
            st.session_state['filters'] = (min_funding, max_funding, field, status)

    if 'filters' in st.session_state:
        min_funding, max_funding, field, status = st.session_state['filters']
        projects = fetch_projects(min_funding, max_funding, field, status)
        if projects:
            st.write("Filtered Projects Overview:")
            st.table(projects)
        else:
            st.write("No project data available according to your filters.")
    else:
        query = supabase.table("projects").select("*")  # Fetch all projects
        response = query.execute()
        projects = response.data
        if projects:
            st.table(projects)
        else:
            st.write("No projects found.")

def fetch_projects(min_funding, max_funding, field, status):
    query = supabase.table("projects").select("*")

    if field != 'All':
        query = query.eq('Field', field)
    if status != 'All':
        query = query.eq('Status', status)
    if min_funding > 0 or max_funding < float('inf'):
        query = query.gte('Funding', min_funding).lte('Funding', max_funding)

    response = query.execute()
    return response.data
