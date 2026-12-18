import streamlit as st
from database import fetch_all, execute_query

st.set_page_config(page_title="Appointments", page_icon="📅", layout="wide")

st.title("📅 Appointment Management")
st.write("Book and manage patient appointments.")

try:
    patients = fetch_all(
        "SELECT patient_id, full_name FROM patients ORDER BY full_name"
    )

    doctors = fetch_all(
        "SELECT doctor_id, doctor_name, specialization FROM doctors ORDER BY doctor_name"
    )

    if not patients:
        st.warning("Please add patients first.")
    elif not doctors:
        st.warning("Please add doctors first.")
    else:
        patient_options = {
            f"{p['full_name']} (ID: {p['patient_id']})": p["patient_id"]
            for p in patients
        }

        doctor_options = {
            f"{d['doctor_name']} - {d['specialization']} (ID: {d['doctor_id']})": d["doctor_id"]
            for d in doctors
        }

        st.subheader("Book New Appointment")

        with st.form("appointment_form"):
            selected_patient = st.selectbox(
                "Select Patient",
                list(patient_options.keys())
            )

            selected_doctor = st.selectbox(
                "Select Doctor",
                list(doctor_options.keys())
            )

            appointment_date = st.date_input("Appointment Date")
            appointment_time = st.time_input("Appointment Time")
            reason = st.text_input("Reason for Appointment")

            submit = st.form_submit_button("Book Appointment")

            if submit:
                execute_query(
                    """
                    INSERT INTO appointments
                    (patient_id, doctor_id, appointment_date,
                     appointment_time, reason, status)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        patient_options[selected_patient],
                        doctor_options[selected_doctor],
                        appointment_date,
                        appointment_time,
                        reason,
                        "Scheduled"
                    )
                )

                st.success("Appointment booked successfully!")
                st.rerun()

    st.divider()
    st.subheader("All Appointments")

    appointments = fetch_all("""
        SELECT
            a.appointment_id,
            p.full_name AS Patient,
            d.doctor_name AS Doctor,
            d.specialization AS Specialization,
            a.appointment_date AS Date,
            a.appointment_time AS Time,
            a.reason AS Reason,
            a.status AS Status
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        JOIN doctors d ON a.doctor_id = d.doctor_id
        ORDER BY a.appointment_id DESC
    """)

    st.dataframe(appointments, use_container_width=True)

    if appointments:
        st.subheader("Update Appointment Status")

        appointment_ids = [
            a["appointment_id"] for a in appointments
        ]

        selected_id = st.selectbox(
            "Select Appointment ID",
            appointment_ids
        )

        new_status = st.selectbox(
            "Select New Status",
            ["Scheduled", "Completed", "Cancelled"]
        )

        if st.button("Update Status"):
            execute_query(
                """
                UPDATE appointments
                SET status = %s
                WHERE appointment_id = %s
                """,
                (new_status, selected_id)
            )

            st.success("Appointment status updated successfully!")
            st.rerun()

except Exception as e:
    st.error("Something went wrong.")
    st.code(str(e))