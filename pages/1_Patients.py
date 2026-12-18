import streamlit as st
import pandas as pd
from database import fetch_all, execute_query

st.title("👤 Patient Management")

with st.form("add_patient"):
    st.subheader("Add New Patient")
    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=0, max_value=120, step=1)
    gender = st.selectbox("Gender", ["Female", "Male", "Other", "Prefer not to say"])
    phone = st.text_input("Phone")
    address = st.text_area("Address")
    submitted = st.form_submit_button("Save Patient")

    if submitted:
        if not name.strip():
            st.error("Please enter the patient's name.")
        else:
            execute_query(
                "INSERT INTO patients (full_name, age, gender, phone, address) VALUES (%s, %s, %s, %s, %s)",
                (name.strip(), age, gender, phone.strip(), address.strip())
            )
            st.success("Patient added successfully.")
            st.rerun()

st.subheader("Patient Records")
rows = fetch_all("SELECT * FROM patients ORDER BY patient_id DESC")
st.dataframe(pd.DataFrame(rows), use_container_width=True)

with st.form("delete_patient"):
    patient_id = st.number_input("Patient ID to delete", min_value=1, step=1)
    delete = st.form_submit_button("Delete Patient")
    if delete:
        try:
            execute_query("DELETE FROM patients WHERE patient_id = %s", (patient_id,))
            st.success("Patient deleted, if that ID existed.")
            st.rerun()
        except Exception:
            st.error("This patient may have appointments or bills linked to their record. Remove linked records first.")
