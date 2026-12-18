import streamlit as st
from database import fetch_all

st.set_page_config(page_title="Hospital Management System", page_icon="🏥", layout="wide")

st.title("🏥 Hospital Management System")
st.write("A simple project using Python, Streamlit and MySQL.")

try:
    patients = fetch_all("SELECT COUNT(*) AS total FROM patients")[0]["total"]
    doctors = fetch_all("SELECT COUNT(*) AS total FROM doctors")[0]["total"]
    appointments = fetch_all("SELECT COUNT(*) AS total FROM appointments")[0]["total"]

    unpaid = fetch_all(
        "SELECT COALESCE(SUM(amount), 0) AS total FROM bills WHERE payment_status = 'Unpaid'"
    )[0]["total"]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Patients", patients)
    c2.metric("Total Doctors", doctors)
    c3.metric("Appointments", appointments)
    c4.metric("Unpaid Bills", f"₹{unpaid}")

    st.subheader("Recent Appointments")

    rows = fetch_all("""
        SELECT
            a.appointment_id,
            p.full_name AS patient,
            d.doctor_name AS doctor,
            a.appointment_date,
            a.appointment_time,
            a.status
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
        ORDER BY a.appointment_date DESC, a.appointment_time DESC
        LIMIT 10
    """)

    st.dataframe(rows, use_container_width=True)

except Exception as e:
    st.error("Database error. Please check your SQL tables and column names.")
    st.code(str(e))

st.info("Use the pages in the left sidebar to manage patients, doctors, appointments and bills.")