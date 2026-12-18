# Hospital Management System

A simple educational project built with Python, Streamlit and MySQL.

## Modules
- Dashboard
- Patient Management
- Doctor Management
- Appointment Management
- Billing Management

## Folder structure
```text
Hospital_Management_System/
├── app.py
├── database.py
├── requirements.txt
├── .env.example
├── README.md
├── database/
│   └── hospital.sql
└── pages/
    ├── 1_Patients.py
    ├── 2_Doctors.py
    ├── 3_Appointments.py
    └── 4_Billing.py
```

## Setup (Windows / VS Code)
1. Install Python 3.10+ and MySQL Server.
2. Open MySQL Workbench and run `database/hospital.sql`.
3. Copy `.env.example` and rename the copy to `.env`.
4. Enter your MySQL password in `.env`.
5. Open terminal in this folder and run:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

Use fictional patient information for testing. This is a college/learning project,
not a production hospital system. Do not upload your `.env` file to GitHub.
