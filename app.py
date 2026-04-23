import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# ---------------- DATABASE ----------------
conn = sqlite3.connect("hospital.db", check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    symptoms TEXT,
    disease TEXT,
    medicine TEXT,
    date TEXT
)
""")
conn.commit()

# ---------------- UI ----------------
st.title("🏥 Smart Patient Health Record System")

menu = st.sidebar.selectbox("Menu", ["Add Patient", "View Patients", "Search Patient"])

# ---------------- ADD PATIENT ----------------
if menu == "Add Patient":
    st.header("➕ Add Patient Record")

    name = st.text_input("Patient Name")
    age = st.number_input("Age", min_value=0)
    symptoms = st.text_area("Symptoms")
    disease = st.text_input("Diagnosis (Doctor)")
    medicine = st.text_input("Prescribed Medicine")

    if st.button("Submit"):
        if name and symptoms and disease:
            date = datetime.now().strftime("%Y-%m-%d %H:%M")

            c.execute("""
                INSERT INTO patients (name, age, symptoms, disease, medicine, date) 
                VALUES (?, ?, ?, ?, ?, ?)
            """, (name, age, symptoms, disease, medicine, date))

            conn.commit()
            st.success("✅ Patient record added successfully!")
        else:
            st.warning("⚠️ Please fill all required fields")

# ---------------- VIEW PATIENTS ----------------
elif menu == "View Patients":
    st.header("📋 All Patient Records")

    df = pd.read_sql_query("SELECT * FROM patients", conn)

    if not df.empty:
        st.dataframe(df)

        # Optional chart
        st.subheader("📊 Disease Distribution")
        st.bar_chart(df["disease"].value_counts())
    else:
        st.info("No records found")

# ---------------- SEARCH PATIENT ----------------
elif menu == "Search Patient":
    st.header("🔍 Search Patient")

    search_name = st.text_input("Enter patient name")

    if st.button("Search"):
        query = f"SELECT * FROM patients WHERE name LIKE '%{search_name}%'"
        results = pd.read_sql_query(query, conn)

        if not results.empty:
            st.dataframe(results)
        else:
            st.warning("No patient found")