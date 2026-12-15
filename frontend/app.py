import random

import requests
import streamlit as st


BASE_URL = "http://127.0.0.1:8000"


def random_patient_data():
    return {
        "Age": random.randint(60, 90),
        "Gender": random.randint(0, 1),
        "Ethnicity": random.randint(0, 3),
        "EducationLevel": random.randint(0, 3),
        "BMI": round(random.uniform(15, 40), 2),
        "Smoking": random.randint(0, 1),
        "AlcoholConsumption": round(random.uniform(0, 20), 2),
        "PhysicalActivity": round(random.uniform(0, 10), 2),
        "DietQuality": round(random.uniform(0, 10), 2),
        "SleepQuality": round(random.uniform(4, 10), 2),
        "FamilyHistoryAlzheimers": random.randint(0, 1),
        "CardiovascularDisease": random.randint(0, 1),
        "Diabetes": random.randint(0, 1),
        "Depression": random.randint(0, 1),
        "HeadInjury": random.randint(0, 1),
        "Hypertension": random.randint(0, 1),
        "SystolicBP": random.randint(90, 180),
        "DiastolicBP": random.randint(60, 120),
        "CholesterolTotal": round(random.uniform(150, 300), 2),
        "CholesterolLDL": round(random.uniform(50, 200), 2),
        "CholesterolHDL": round(random.uniform(20, 100), 2),
        "CholesterolTriglycerides": round(random.uniform(50, 400), 2),
        "MMSE": round(random.uniform(0, 30), 2),
        "FunctionalAssessment": round(random.uniform(0, 10), 2),
        "MemoryComplaints": random.randint(0, 1),
        "BehavioralProblems": random.randint(0, 1),
        "ADL": round(random.uniform(0, 10), 2),
        "Confusion": random.randint(0, 1),
        "Disorientation": random.randint(0, 1),
        "PersonalityChanges": random.randint(0, 1),
        "DifficultyCompletingTasks": random.randint(0, 1),
        "Forgetfulness": random.randint(0, 1),
    }


st.title("Alzheimer's risk demo")

if st.button("Send random patient data"):
    patient_data = random_patient_data()
    st.subheader("Sent patient data")
    st.json(patient_data)

    try:
        response = requests.get(
            f"{BASE_URL}/diagnose",
            json=patient_data,
            timeout=10,
        )
        response.raise_for_status()
        result = response.json()
    except ValueError:
        st.error("The backend returned an invalid JSON response.")
    except requests.RequestException as error:
        st.error(f"Could not request a diagnosis: {error}")
    else:
        st.subheader("Backend response")
        st.json(result)
        if not isinstance(result, dict) or "Diagnosis" not in result:
            st.warning("The backend response does not contain a Diagnosis value yet.")
