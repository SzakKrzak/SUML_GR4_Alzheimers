from typing import Literal
from pydantic import BaseModel, Field


class PatientInput(BaseModel):
    # Dane demograficzne i edukacja
    Age: int = Field(..., ge=60, le=90, description="Wiek pacjenta w latach (60–90)")
    Gender: Literal[0, 1] = Field(..., description="Płeć: 0 = mężczyzna, 1 = kobieta")
    Ethnicity: Literal[0, 1, 2, 3] = Field(
        ...,
        description="Pochodzenie etniczne: 0 = kaukaskie, 1 = afroamerykańskie, 2 = azjatyckie, 3 = inne",
    )
    EducationLevel: Literal[0, 1, 2, 3] = Field(
        ...,
        description="Poziom wykształcenia: 0 = brak, 1 = średnie, 2 = licencjat, 3 = wyższe",
    )

    # Styl życia i pomiary podstawowe
    BMI: float = Field(..., ge=15.0, le=40.0, description="Wskaźnik masy ciała BMI (15–40)")
    Smoking: Literal[0, 1] = Field(..., description="Palenie tytoniu: 0 = nie, 1 = tak")
    AlcoholConsumption: float = Field(
        ..., ge=0.0, le=20.0, description="Spożycie alkoholu w jednostkach tygodniowo (0–20)"
    )
    PhysicalActivity: float = Field(
        ..., ge=0.0, le=10.0, description="Aktywność fizyczna w godzinach tygodniowo (0–10)"
    )
    DietQuality: float = Field(..., ge=0.0, le=10.0, description="Ocena jakości diety (0–10)")
    SleepQuality: float = Field(..., ge=4.0, le=10.0, description="Ocena jakości snu (4–10)")

    # Historia medyczna
    FamilyHistoryAlzheimers: Literal[0, 1] = Field(
        ..., description="Choroba Alzheimera w rodzinie: 0 = nie, 1 = tak"
    )
    CardiovascularDisease: Literal[0, 1] = Field(
        ..., description="Choroby układu krążenia: 0 = nie, 1 = tak"
    )
    Diabetes: Literal[0, 1] = Field(..., description="Cukrzyca: 0 = nie, 1 = tak")
    Depression: Literal[0, 1] = Field(..., description="Depresja: 0 = nie, 1 = tak")
    HeadInjury: Literal[0, 1] = Field(
        ..., description="Uraz głowy w wywiadzie: 0 = nie, 1 = tak"
    )
    Hypertension: Literal[0, 1] = Field(..., description="Nadciśnienie: 0 = nie, 1 = tak")

    # Pomiary kliniczne
    SystolicBP: int = Field(
        ..., ge=90, le=180, description="Ciśnienie skurczowe krwi w mmHg (90–180)"
    )
    DiastolicBP: int = Field(
        ..., ge=60, le=120, description="Ciśnienie rozkurczowe krwi w mmHg (60–120)"
    )
    CholesterolTotal: float = Field(
        ..., ge=150.0, le=300.0, description="Cholesterol całkowity w mg/dL (150–300)"
    )
    CholesterolLDL: float = Field(
        ..., ge=50.0, le=200.0, description="Cholesterol LDL w mg/dL (50–200)"
    )
    CholesterolHDL: float = Field(
        ..., ge=20.0, le=100.0, description="Cholesterol HDL w mg/dL (20–100)"
    )
    CholesterolTriglycerides: float = Field(
        ..., ge=50.0, le=400.0, description="Trójglicerydy w mg/dL (50–400)"
    )

    # Ocena poznawcza i funkcjonalna
    MMSE: float = Field(
        ...,
        ge=0.0,
        le=30.0,
        description="Wynik testu MMSE (0–30); niższy oznacza większe zaburzenia poznawcze",
    )
    FunctionalAssessment: float = Field(
        ...,
        ge=0.0,
        le=10.0,
        description="Ocena funkcjonalna (0–10); niższy wynik oznacza większe upośledzenie",
    )
    MemoryComplaints: Literal[0, 1] = Field(
        ..., description="Skargi na problemy z pamięcią: 0 = nie, 1 = tak"
    )
    BehavioralProblems: Literal[0, 1] = Field(
        ..., description="Problemy z zachowaniem: 0 = nie, 1 = tak"
    )
    ADL: float = Field(
        ...,
        ge=0.0,
        le=10.0,
        description="Skala podstawowych czynności dnia codziennego ADL (0–10);",
    )

    # Objawy
    Confusion: Literal[0, 1] = Field(..., description="Dezorientacja/splątanie: 0 = nie, 1 = tak")
    Disorientation: Literal[0, 1] = Field(
        ..., description="Zaburzenia orientacji w czasie/miejscu: 0 = nie, 1 = tak"
    )
    PersonalityChanges: Literal[0, 1] = Field(
        ..., description="Zmiany osobowości: 0 = nie, 1 = tak"
    )
    DifficultyCompletingTasks: Literal[0, 1] = Field(
        ..., description="Trudności z wykonywaniem zadań: 0 = nie, 1 = tak"
    )
    Forgetfulness: Literal[0, 1] = Field(..., description="Zapominalstwo: 0 = nie, 1 = tak")
