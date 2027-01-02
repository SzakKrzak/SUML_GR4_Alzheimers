import os
import requests
import streamlit as st


BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

gender_d = {0: "Mężczyzna", 1: "Kobieta"}
ethnicity_d = {0: "Kaukaskie", 1: "Afroamerykańskie", 2: "Azjatyckie", 3: "Inne"}
education_d = {0: "Brak", 1: "Średnie", 2: "Licencjat", 3: "Wyższe"}
yes_no_d = {0: "Nie", 1: "Tak"}

def main():
    st.set_page_config(page_title="Detekcja choroby Alzheimera")

    overview = st.container()
    left, right = st.columns(2)
    prediction = st.container()

    with overview:
        st.title("Wstępna ocena ryzyka choroby Alzheimera")
        st.write("Aplikacja nie zastępuje diagnozy lekarskiej")

    with left:
        st.subheader("Dane demograficzne")
        age_slider = st.slider("Wiek", min_value=60, max_value=90, value=70)
        gender_radio = st.radio(
        "Płeć",
            list(gender_d.keys()),
            format_func=lambda x: gender_d[x]
        )
        ethnicity_radio = st.radio(
            "Pochodzenie etniczne",
            list(ethnicity_d.keys()),
            format_func=lambda x: ethnicity_d[x]
        )
        education_radio = st.radio(
            "Poziom wykształcenia",
            list(education_d.keys()),
            format_func=lambda x: education_d[x]
        )

        st.subheader("Styl życia")
        bmi_slider = st.slider("BMI", min_value=15.0, max_value=40.0, value=24.5, step=0.1)
        smoking_radio = st.radio("Palenie tytoniu", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        alcohol_slider = st.slider("Alkohol (jednostki/tydz.)", min_value=0.0, max_value=20.0, value=4.0, step=0.5)
        activity_slider = st.slider("Aktywność fizyczna (godz./tydz.)", min_value=0.0, max_value=10.0, value=3.5, step=0.5)
        diet_slider = st.slider("Jakość diety (0-10)", min_value=0.0, max_value=10.0, value= 6.0, step=0.5)
        sleep_slider = st.slider("Jakość snu (4-10)", min_value=4.0, max_value=10.0, value= 7.0, step=0.5)

        st.subheader("Historia medyczna")
        family_history_radio = st.radio("Alzheimer w rodzinie",list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        cardio_radio = st.radio("Choroby układu krążenia", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        diabetes_radio = st.radio("Cukrzyca", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        depression_radio = st.radio("Depresja", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        head_injury_radio = st.radio("Uraz głowy", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        hypertension_radio = st.radio("Nadciśnienie", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])

    with right:
        st.subheader("Pomiary kliniczne")
        systolic_slider = st.slider("Ciśnienie skurczowe (mmHg)", min_value=90, max_value=180, value=120)
        diastolic_slider = st.slider("Ciśnienie rozkurczowe (mmHg)", min_value=60, max_value=120, value=80)
        chol_total_slider = st.slider("Cholesterol całkowity (mg/dL)", min_value=150.0, max_value=300.0, value=200.0)
        chol_ldl_slider = st.slider("Cholesterol LDL (mg/dL)", min_value=50.0, max_value=200.0, value=110.0)
        chol_hdl_slider = st.slider("Cholesterol HDL (mg/dL)", min_value=20.0, max_value=100.0, value=55.0)
        chol_trig_slider = st.slider("Trójglicerydy (mg/dL)", min_value=50.0, max_value=400.0, value=150.0)

        st.subheader("Ocena poznawcza i objawy")
        mmse_slider = st.slider("Test MMSE (0-30)", min_value=0.0, max_value=30.0, value=25.0, step=0.5)
        func_slider = st.slider("Ocena funkcjonalna (0-10)", min_value=0.0, max_value=10.0, value=7.0, step=0.5)
        adl_slider = st.slider("Skala ADL (0-10)", min_value=0.0, max_value=10.0, value=7.0, step=0.5)
        memory_radio = st.radio("Problemy z pamięcią", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        behaviour_radio = st.radio("Problemy z zachowaniem", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        confusion_radio = st.radio("Dezorientacja / splątanie", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        disorientation_radio = st.radio("Zaburzenia orientacji", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        personality_radio = st.radio("Zmiany osobowości", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        task_radio = st.radio("Trudności z wykonywaniem zadań", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])
        forgetfulness_radio = st.radio("Zapominalstwo", list(yes_no_d.keys()), format_func=lambda x: yes_no_d[x])

    data = {
        "Age": age_slider,
        "Gender": gender_radio,
        "Ethnicity": ethnicity_radio,
        "EducationLevel": education_radio,
        "BMI": bmi_slider,
        "Smoking": smoking_radio,
        "AlcoholConsumption": alcohol_slider,
        "PhysicalActivity": activity_slider,
        "DietQuality": diet_slider,
        "SleepQuality": sleep_slider,
        "FamilyHistoryAlzheimers": family_history_radio,
        "CardiovascularDisease": cardio_radio,
        "Diabetes": diabetes_radio,
        "Depression": depression_radio,
        "HeadInjury": head_injury_radio,
        "Hypertension": hypertension_radio,
        "SystolicBP": systolic_slider,
        "DiastolicBP": diastolic_slider,
        "CholesterolTotal": chol_total_slider,
        "CholesterolLDL": chol_ldl_slider,
        "CholesterolHDL": chol_hdl_slider,
        "CholesterolTriglycerides": chol_trig_slider,
        "MMSE": mmse_slider,
        "FunctionalAssessment": func_slider,
        "MemoryComplaints": memory_radio,
        "BehavioralProblems": behaviour_radio,
        "ADL": adl_slider,
        "Confusion": confusion_radio,
        "Disorientation": disorientation_radio,
        "PersonalityChanges": personality_radio,
        "DifficultyCompletingTasks": task_radio,
        "Forgetfulness": forgetfulness_radio,
    }

    with prediction:
        if st.button("Sprawdź wynik"):
            response = requests.post(f"{BACKEND_URL}/predict/", json=data)
            if response.status_code == 200:
                diagnosis = response.json()["diagnosis"]
                wynik = "Tak (podwyższone ryzyko)" if diagnosis == 1 else "Nie (niskie ryzyko)"
                st.header(f"Czy wykryto ryzyko choroby Alzheimera? {wynik}")
            else:
                st.error(f"Błąd połączenia z backendem: {response.status_code}")

if __name__ == "__main__":
    main()