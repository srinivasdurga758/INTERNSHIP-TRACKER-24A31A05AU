import streamlit as st
import pandas as pd

st.set_page_config(page_title="Internship Tracker", page_icon="🎓", layout="wide")
st.title("🎓 Internship Tracker Dashboard")

menu = ["🏠 Home", "➕ Add Internship", "📋 Internship List", "🔍 Search Internship"]
choice = st.sidebar.selectbox("Menu", menu)

if "internships" not in st.session_state:
    st.session_state["internships"] = pd.DataFrame(
        columns=["Student Name", "Company", "Domain", "Start Date", "End Date", "Status"]
    )

if choice == "🏠 Home":
    st.subheader("Welcome to the Internship Tracker System")
    st.write("This dashboard helps track and manage internship details of students easily.")
    st.success("System Ready ✅")

elif choice == "➕ Add Internship":
    st.subheader("Add Internship Details")
    with st.form("intern_form"):
        name = st.text_input("Student Name")
        company = st.text_input("Company Name")
        domain = st.text_input("Internship Domain")
        start_date = st.date_input("Start Date")
        end_date = st.date_input("End Date")
        status = st.selectbox("Status", ["Ongoing", "Completed", "Pending"])
        submit = st.form_submit_button("Add Internship")
        if submit:
            new_data = pd.DataFrame([[name, company, domain, start_date, end_date, status]],
                                    columns=["Student Name", "Company", "Domain", "Start Date", "End Date", "Status"])
            st.session_state["internships"] = pd.concat([st.session_state["internships"], new_data], ignore_index=True)
            st.success(f"Internship for '{name}' added successfully!")

elif choice == "📋 Internship List":
    st.subheader("All Internship Records")
    st.dataframe(st.session_state["internships"])

elif choice == "🔍 Search Internship":
    st.subheader("Search Internship by Status")
    filter_status = st.selectbox("Select Status", ["Ongoing", "Completed", "Pending"])
    results = st.session_state["internships"][st.session_state["internships"]["Status"] == filter_status]
    if not results.empty:
        st.success(f"Found {len(results)} internship(s) with status '{filter_status}':")
        st.dataframe(results)
    else:
        st.warning("No internships found with this status.")
