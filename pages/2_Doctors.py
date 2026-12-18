import streamlit as st
import pandas as pd
from database import fetch_all, execute_query

st.title("🩺 Doctor Management")

with st.form("add_doctor"):
    st.subheader("Add New Doctor")

    name = st.text_input("Doctor Name")
    specialization = st.text_input("Specialization")
    phone = st.text_input("Phone")
    days = st.text_input("Available Days (e.g. Mon-Fri)")

    submitted = st.form_submit_button("Save Doctor")

    if submitted:
        if not name.strip() or not specialization.strip():
            st.error("Doctor name and specialization are required.")
        else:
            try:
                execute_query(
                    """INSERT INTO doctors
                    (doctor_name, specialization, phone, available_days)
                    VALUES (%s, %s, %s, %s)""",
                    (name.strip(), specialization.strip(),
                     phone.strip(), days.strip())
                )

                st.success("Doctor added successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Error: {e}")

st.subheader("Doctor Records")

doctors = fetch_all(
    "SELECT * FROM doctors ORDER BY doctor_id DESC"
)

if doctors:
    st.dataframe(pd.DataFrame(doctors), use_container_width=True)
else:
    st.info("No doctor records found.")