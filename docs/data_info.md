## `alzheimers_disease_data` — Alzheimer's Disease Dataset

- **Problem:** Predict whether a patient has been diagnosed with Alzheimer's disease.
- **Source:** [Kaggle — Alzheimer's Disease Dataset](https://www.kaggle.com/datasets/rabieelkharoua/alzheimers-disease-dataset).
- **License:** CC BY 4.0.
- **Download:** [Kaggle dataset archive](https://www.kaggle.com/api/v1/datasets/download/rabieelkharoua/alzheimers-disease-dataset). The archive contains `alzheimers_disease_data.csv` (about 591 KB).
- **Target:** `Diagnosis`.
- **Positive class:** `1` (diagnosed with Alzheimer's disease).
- **Class distribution:** 760 positive records out of 2,149 (35.36%); the remaining 1,389 records have `Diagnosis = 0`.

The CSV contains 2,149 records and 35 columns. Kaggle describes the dataset as synthetic. Use the 32 features below as model inputs. Category encodings, units, and score ranges follow the [dataset description on Kaggle](https://www.kaggle.com/datasets/rabieelkharoua/alzheimers-disease-dataset).

### Allowed features

| Column | Type | Description |
|---|---|---|
| `Age` | Numeric (years) | Patient age (60–90). |
| `Gender` | Categorical (`0` = male, `1` = female) | Gender category. |
| `Ethnicity` | Categorical (`0` = Caucasian, `1` = African American, `2` = Asian, `3` = Other) | Ethnicity category. |
| `EducationLevel` | Categorical (`0` = none, `1` = high school, `2` = bachelor's, `3` = higher) | Education-level category. |
| `BMI` | Numeric | Body mass index (15–40). |
| `Smoking` | Binary (`0` = no, `1` = yes) | Smoking status. |
| `AlcoholConsumption` | Numeric (units per week) | Weekly alcohol consumption (0–20). |
| `PhysicalActivity` | Numeric (hours per week) | Weekly physical activity (0–10). |
| `DietQuality` | Numeric score (0–10) | Diet quality. |
| `SleepQuality` | Numeric score (4–10) | Sleep quality. |
| `FamilyHistoryAlzheimers` | Binary (`0` = no, `1` = yes) | Family history of Alzheimer's disease. |
| `CardiovascularDisease` | Binary (`0` = no, `1` = yes) | Cardiovascular disease. |
| `Diabetes` | Binary (`0` = no, `1` = yes) | Diabetes. |
| `Depression` | Binary (`0` = no, `1` = yes) | Depression. |
| `HeadInjury` | Binary (`0` = no, `1` = yes) | History of head injury. |
| `Hypertension` | Binary (`0` = no, `1` = yes) | Hypertension. |
| `SystolicBP` | Numeric (mmHg) | Systolic blood pressure (90–180). |
| `DiastolicBP` | Numeric (mmHg) | Diastolic blood pressure (60–120). |
| `CholesterolTotal` | Numeric (mg/dL) | Total cholesterol (150–300). |
| `CholesterolLDL` | Numeric (mg/dL) | LDL cholesterol (50–200). |
| `CholesterolHDL` | Numeric (mg/dL) | HDL cholesterol (20–100). |
| `CholesterolTriglycerides` | Numeric (mg/dL) | Triglycerides (50–400). |
| `MMSE` | Numeric score (0–30) | Mini-Mental State Examination score; lower scores indicate greater cognitive impairment. |
| `FunctionalAssessment` | Numeric score (0–10) | Functional assessment; lower scores indicate greater impairment. |
| `MemoryComplaints` | Binary (`0` = no, `1` = yes) | Presence of memory complaints. |
| `BehavioralProblems` | Binary (`0` = no, `1` = yes) | Presence of behavioral problems. |
| `ADL` | Numeric score (0–10) | Activities of Daily Living; lower scores indicate greater impairment. |
| `Confusion` | Binary (`0` = no, `1` = yes) | Presence of confusion. |
| `Disorientation` | Binary (`0` = no, `1` = yes) | Presence of disorientation. |
| `PersonalityChanges` | Binary (`0` = no, `1` = yes) | Presence of personality changes. |
| `DifficultyCompletingTasks` | Binary (`0` = no, `1` = yes) | Presence of difficulty completing tasks. |
| `Forgetfulness` | Binary (`0` = no, `1` = yes) | Presence of forgetfulness. |

### Excluded columns

| Column | Reason |
|---|---|
| `PatientID` | Unique patient/record identifier; not a clinical input feature. |
| `Diagnosis` | Target label. It must not be included among the input features (`X`). |
| `DoctorInCharge` | Identifier-like field; the CSV contains only the masked value `XXXConfid`, so it provides no useful model input. |

Use `Diagnosis` only as the target (`y`). Do not include `PatientID` or `DoctorInCharge` in `X`.
