import streamlit as st
import pandas as pd
from datetime import date
from database import fetch_all, execute_query

st.title("💳 Billing Management")
patients = fetch_all("SELECT patient_id, full_name FROM patients ORDER BY full_name")

if not patients:
    st.warning("Add a patient before creating a bill.")
else:
    patient_map = {f'{p["full_name"]} (ID: {p["patient_id"]})': p["patient_id"] for p in patients}
    with st.form("create_bill"):
        st.subheader("Create Bill")
        patient_label = st.selectbox("Patient", list(patient_map.keys()))
        bill_date = st.date_input("Bill Date", value=date.today())
        description = st.text_input("Description")
        amount = st.number_input("Amount (₹)", min_value=0.0, step=100.0)
        payment_status = st.selectbox("Payment Status", ["Unpaid", "Paid"])
        submitted = st.form_submit_button("Save Bill")

        if submitted:
            if not description.strip():
                st.error("Enter a bill description.")
            else:
                execute_query(
                    """INSERT INTO bills
                       (patient_id, bill_date, description, amount, payment_status)
                       VALUES (%s, %s, %s, %s, %s)""",
                    (patient_map[patient_label], bill_date, description.strip(), amount, payment_status)
                )
                st.success("Bill saved successfully.")
                st.rerun()

st.subheader("Bill Records")
rows = fetch_all("""
    SELECT b.bill_id, p.full_name AS patient, b.bill_date,
           b.description, b.amount, b.payment_status
    FROM bills b
    JOIN patients p ON b.patient_id = p.patient_id
    ORDER BY b.bill_id DESC
""")
st.dataframe(pd.DataFrame(rows), use_container_width=True)

if rows:
    with st.form("mark_bill_paid"):
        bill_id = st.selectbox("Bill ID to update", [r["bill_id"] for r in rows])
        update = st.form_submit_button("Mark as Paid")
        if update:
            execute_query("UPDATE bills SET payment_status = 'Paid' WHERE bill_id = %s", (bill_id,))
            st.success("Bill marked as paid.")
            st.rerun()
