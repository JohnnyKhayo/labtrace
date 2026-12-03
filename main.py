import streamlit as st
import database
import sqlite3
import auth
from collections import Counter
import pandas as pd
import scraper

st.set_page_config(page_title="LabTrace", layout="wide")

#initialize database tbls
database.create_table()
auth.create_users_table()


#Authentication interface
def show_authentication():
    st.title("LabTrace")
    st.write("Track lab samples and their status.")

    tab1, tab2 = st.tabs(["Login", "Register"])

    #login form
    with tab1:
        st.subheader("Staff Login")
        with st.form("login_form"):
            email = st.text_input("Email Address")
            password = st.text_input("Password", type="password")

            submitted = st.form_submit_button("Login")
            if submitted:
                success, result = auth.authenticate_user(email, password)
                if success:
                    st.session_state.user = result
                    st.success("Login successful.")
                    st.rerun()
                else:
                    st.error(result)

#Registration
    with tab2:
        st.subheader("Create Staff Account")
        with st.form("registration_form"):
            full_name = st.text_input("Full Name")
            email = st.text_input("Email Address")

            password = st.text_input("Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")

            submitted = st.form_submit_button("Create Account")

            if submitted:
                success, message = auth.register_user(
                    full_name,
                    email,
                    password,
                    confirm_password)
                if success:
                    st.success(message)
                    st.info("You can now log in using your new account.")
                else:
                     st.error(message)


#analytics Analytics
def show_overview(samples):

    st.subheader("Dashboard Overview")
    status_counts = Counter(s["status"] for s in samples)
    type_counts = Counter(s["sample_type"] for s in samples)

# divide dashboard 3 columns for summary metrics.
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Samples", len(samples))
    col2.metric("Sample Types", len(type_counts))
    col3.metric("Status Categories", len(status_counts))

    st.divider()

    if not samples:
        st.info("No sample records available yet.")
        return

    chart1, chart2 = st.columns(2)

# status chart
    with chart1:
        st.write("**Samples by Status**")

        status_data = pd.DataFrame(
            status_counts.items(),
            columns=["Status", "Count"]).set_index("Status")

        st.bar_chart(status_data, height=250)

# sample type freq data>dataframe
    with chart2:
        st.write("**Samples by Type**")

        type_data = pd.DataFrame(type_counts.items(),
            columns=["Sample Type", "Count"]).set_index("Sample Type")

        st.bar_chart(type_data, height=250)


#Export function/csv
def export_samples(samples):
    if not samples:
        st.info("No samples available to export.")
        return

    df = pd.DataFrame(samples)
    csv_data = df.to_csv(index=False)
    st.download_button(label="Download Samples CSV", data=csv_data, file_name="labtrace_samples.csv", mime="text/csv")

@st.cache_data(ttl=3600)
def load_guidelines():
    return scraper.fetch_guidelines()

#Main application
def show_dashboard():

    user = st.session_state.user

    st.title("LabTrace")
    st.write("Track laboratory samples and their status.")

    # User inf and logout
    col1, col2 = st.columns([4, 1]) #user info allocated more screen space than logout btn

    with col1:
        st.write(f"Welcome, **{user['full_name']}**")
        st.caption(f"Role: {user['role']}")

    with col2:
        if st.button("Logout"):
            del st.session_state.user
            st.rerun()

#connect analytics to dashboard
    samples = database.get_all_samples()
    show_overview(samples)
    export_samples(samples)


    # Guidelines
    with st.expander("Specimen Collection Guidelines (Texas DSHS)"):
        guidelines = load_guidelines()

        if not guidelines:
            st.info("No guidelines were retrieved.")

        elif guidelines[0]["title"] == "Network error":
            st.warning("Guidelines temporarily unavailable.")
            st.caption(guidelines[0]["summary"])

        elif guidelines[0]["title"] == "Extraction error":
            st.warning(guidelines[0]["summary"])

        else:
            for item in guidelines:
                st.markdown(f"**{item['title']}**")
                st.write(item["summary"])
                st.divider()

            st.caption(
                "Source: Texas DSHS Laboratory Testing Services Manual. "
                "Data is cached."
        )

    
    st.divider()

    # sample management tabs
    tab1, tab2, tab3, tab4 = st.tabs( ["List", "Add", "Update", "Delete"])
    
    # LIST SAMPLES
    with tab1:
        st.subheader("All Samples")
        search = st.text_input("Search by Sample ID or Type","")
        samples = database.get_all_samples()

        if search and search.strip():
            term = search.strip().lower()

            samples = [
                s for s in samples
                if term in str(s.get("sample_id") or "").lower()
                or term in str(s.get("sample_type") or "").lower()]

# Display matching records in an interactive data table.
        if samples:
            st.dataframe(samples, use_container_width=True)
        else:
            st.info("No samples found.")

    # ADD SAMPLE
    with tab2:
        st.subheader("Add New Sample")

        if "form_key" not in st.session_state:
            st.session_state.form_key = 0

        with st.form(key=f"add_form_{st.session_state.form_key}"):

            sample_id = st.text_input("Sample ID", placeholder="e.g. SMP-001", help="Letters, numbers, and hyphens only")
            sample_type = st.text_input("Sample Type", placeholder="e.g. Blood, Urine, Tissue")
            collected_by = st.text_input("Collected By", placeholder="Name of person who collected the sample")
            notes = st.text_area("Notes (optional)", placeholder="Any additional information")

            submitted = st.form_submit_button("Add Sample")

            if submitted:

                from sample import Sample
                # create sample object using submitted info
                sample = Sample(sample_id, sample_type, collected_by, notes=notes)
                #run object val method
                error = sample.is_valid()

                if error:
                    st.error(error)

                else:
                    try:
                        database.add_sample(sample)
                        st.session_state.form_key += 1
                        st.success("Sample added successfully.")
                        st.rerun()

                    except sqlite3.IntegrityError:
                        st.error("A sample with this ID already exists.")

                    except sqlite3.Error:
                        st.error("A database error occurred. Please try again.")

    # UPDATE SAMPLE
    with tab3:
        st.subheader("Update Sample Status")
        samples = database.get_all_samples()

        if not samples:
            st.info("No samples to update.")

        else:
            sample_ids = [s["sample_id"] for s in samples]

            selected_id = st.selectbox("Select Sample", sample_ids)

            from sample import Sample

            new_status = st.selectbox("New Status", Sample.STATUSES)

            if st.button("Update Status"):

                try:
                    updated = database.update_sample_status(
                        selected_id, new_status)

                    if updated:
                        st.success(f"Status updated to {new_status}")
                        st.rerun()

                    else:
                        st.warning("Sample not found. No changes were made.")

                except sqlite3.Error:
                    st.error("Could not update sample status due to a database error.")

    # Delete SAMPLE
    with tab4:
        st.subheader("Delete Sample")
        samples = database.get_all_samples()

        if not samples:
            st.info("No samples to delete.")

        else:
            sample_ids = [s["sample_id"] for s in samples]

            selected_id = st.selectbox(
                "Select Sample to Delete", sample_ids, key="delete_select")

        # reset confirmation checkbox
            if st.session_state.get("reset_delete_confirm", False):
                st.session_state.delete_confirm = False
                st.session_state.reset_delete_confirm = False

            confirm = st.checkbox("I confirm I want to delete this sample", key="delete_confirm")

            if st.button("Delete Sample", disabled=not confirm):

                try:
                    database.delete_sample(selected_id)
                    st.session_state.reset_delete_confirm = True
                    st.success("Sample deleted.")
                    st.rerun()

                except sqlite3.Error:
                    st.error("Could not delete sample due to a database error.")


# MY APP ENTRY POINT

if "user" not in st.session_state:
    show_authentication()

else:
    show_dashboard()



# https://www.dshs.texas.gov/