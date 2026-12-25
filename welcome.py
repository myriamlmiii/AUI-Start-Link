import streamlit as st
from directory import filter_projects


def welcome(load_projects):
    st.sidebar.header("About the incubator")
    st.sidebar.write("Founded by Meriem Lmoubariki and Aya Omraty")
    st.sidebar.write("m.lmoubariki@aui.ma")
    st.subheader("Student projects")
    st.write("Find a team to mentor or support at Al Akhawayn University.")
    with st.sidebar:
        field = st.selectbox("Field", ["All", "Tech", "Health", "Education", "Environment"])
        status = st.selectbox("Status", ["All", "Active", "Completed", "Pending"])
        low = st.number_input("Minimum funding", 0, value=0, step=500)
        high = st.number_input("Maximum funding", 0, value=1000000, step=500)
    if low > high:
        st.warning("The minimum cannot exceed the maximum.")
        return
    try:
        rows = load_projects()
    except Exception:
        st.error("The directory is unavailable. Please check your session and project access.")
        return
    selected = filter_projects(rows, field, status, low, high)
    if selected:
        st.dataframe(selected, hide_index=True)
    else:
        st.info("No projects match these filters.")
