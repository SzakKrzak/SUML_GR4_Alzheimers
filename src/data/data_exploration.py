from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "alzheimers_disease_data.csv"

def prepare_data():
    df_original = pd.read_csv(DATA_PATH)
    df = df_original.copy()
    df = df.drop(columns=["PatientID", "DoctorInCharge"])

    X = df[["FunctionalAssessment", "ADL", "MMSE", "MemoryComplaints", "BehavioralProblems"]]
    y = df["Diagnosis"]
    return X, y

if __name__ == "__main__":
    X, y = prepare_data()

    df = X.copy()
    df["Diagnosis"] = y

    # wygenerowane przez ai
    corr = df.corr()
    plt.figure(figsize=(14, 12))
    plt.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
    plt.colorbar(label="Korelacja")
    plt.xticks(range(len(corr)), corr.columns, rotation=90)
    plt.yticks(range(len(corr)), corr.columns)
    plt.title("Macierz korelacji")
    plt.tight_layout()
    plt.savefig("outputs/correlation_matrix.png", dpi=150)