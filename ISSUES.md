# GitHub Issues — Detekcja choroby Alzheimera (SUML)

Zadania są podzielone na trzy ścieżki dla trzyosobowego zespołu. Wszystkie pliki wskazane w zadaniach należy utworzyć od podstaw. Dane wejściowe to zbiór Kaggle *Alzheimer's Disease Dataset* (ok. 2149 rekordów, 35 kolumn); `PatientID` i `DoctorInCharge` nie mogą być cechami modelu, a `Diagnosis` jest celem 0/1.

## Ścieżka: `role:ml`

### 1. [ML] Przygotowanie danych i eksploracyjna analiza

- **Labels:** `role:ml`, `priority:high`, `type:data`
- **Opis:** Utwórz `notebooks/01_eda.ipynb` i opisz strukturę danych, typy kolumn, braki, duplikaty, rozkład `Diagnosis` oraz potencjalne problemy jakości. Nie dodawaj rzeczywistego pliku CSV do repozytorium.
- **Kryteria akceptacji:**
  - [ ] Notatnik wczytuje `data/alzheimers_disease_data.csv`.
  - [ ] Analiza pokazuje rozkład klas `Diagnosis` i podstawowe statystyki.
  - [ ] Sprawdzone są braki danych, duplikaty i typy kolumn.
  - [ ] Wnioski oraz decyzje dotyczące preprocessingu są zapisane w notatniku.

### 2. [ML] Utworzenie potoku treningowego i porównanie klasyfikatorów

- **Labels:** `role:ml`, `priority:high`, `type:ml`
- **Opis:** Utwórz `src/train.py` z potokiem scikit-learn, który przygotuje dane i porówna `DecisionTreeClassifier` jako baseline z `RandomForestClassifier`. Rozdziel dane treningowe i testowe bez wycieku informacji.
- **Kryteria akceptacji:**
  - [ ] Skrypt usuwa `PatientID` i `DoctorInCharge`, a `Diagnosis` wykorzystuje wyłącznie jako cel.
  - [ ] Podział train/test jest powtarzalny i zachowuje proporcje klas.
  - [ ] Oba modele są uruchamiane przez pipeline scikit-learn.
  - [ ] Raportowane są co najmniej accuracy, precision, recall, F1 i ROC-AUC.
  - [ ] Wybrany pipeline jest zapisywany jako `backend/models/model.joblib` przez joblib.

### 3. [ML] Rejestrowanie eksperymentów i walidacja modelu przez MLflow

- **Labels:** `role:ml`, `priority:medium`, `type:ml`
- **Opis:** Rozszerz `src/train.py` o rejestrowanie eksperymentów MLflow. Loguj konfigurację, metryki i artefakty; opisz kryterium wyboru modelu oraz ograniczenia wyników screeningu.
- **Kryteria akceptacji:**
  - [ ] Osobne uruchomienia Decision Tree i Random Forest są widoczne w MLflow.
  - [ ] Logowane są parametry, metryki i artefakt modelu.
  - [ ] Walidacja jest powtarzalna i nie wykorzystuje zbioru testowego do strojenia.
  - [ ] Wybór modelu opiera się na jawnie wskazanej metryce.
  - [ ] Raport zawiera macierz pomyłek i krótką analizę błędów.

## Ścieżka: `role:backend`

### 4. [Backend] Utworzenie API FastAPI i schematów walidacji

- **Labels:** `role:backend`, `priority:high`, `type:api`
- **Opis:** Utwórz `backend/app/__init__.py`, `backend/app/main.py` i `backend/app/schemas.py`. Zdefiniuj `PatientInput` dla wszystkich 32 cech datasetu bez `PatientID`, `DoctorInCharge` i `Diagnosis`, wraz z opisami i walidacją zakresów. Dodaj `GET /health` oraz początkowy `POST /predict`.
- **Kryteria akceptacji:**
  - [ ] `PatientInput` zawiera wszystkie 32 predyktory datasetu z nazwami wejścia zgodnymi z kolumnami.
  - [ ] Dane dodatkowe i pola spoza kontraktu są odrzucane.
  - [ ] `/health` zwraca status 200.
  - [ ] `/predict` ma jawny schemat odpowiedzi i poprawną walidację wejścia.
  - [ ] API uruchamia się przez Uvicorn i udostępnia dokumentację OpenAPI.

### 5. [Backend] Ładowanie pipeline'u i predykcja ryzyka

- **Labels:** `role:backend`, `priority:high`, `type:api`
- **Opis:** Utwórz `backend/app/model_loader.py` i podłącz zapisany pipeline do `/predict` w `backend/app/main.py`. Zwracaj prawdopodobieństwo klasy 1, predykcję oraz zrozumiałe rekomendacje profilaktyczne oparte na modyfikowalnych danych.
- **Kryteria akceptacji:**
  - [ ] Model ładowany jest z `backend/models/model.joblib`.
  - [ ] Predykcja używa tego samego zestawu i kolejności cech co trening.
  - [ ] Brak modelu zwraca czytelny błąd usługi, a nie wynik pozornie poprawny.
  - [ ] Odpowiedź zawiera prawdopodobieństwo 0–1, klasę 0/1, rekomendacje i zastrzeżenie medyczne.

### 6. [Backend] Kontener backendu i testy API

- **Labels:** `role:backend`, `priority:medium`, `type:devops`
- **Opis:** Utwórz `backend/requirements.txt` i `backend/Dockerfile`. Dodaj testy API w `backend/tests/` dla healthchecku, nieprawidłowego wejścia, inferencji i braku artefaktu modelu.
- **Kryteria akceptacji:**
  - [ ] Obraz bazuje na Pythonie 3.11 i uruchamia aplikację na porcie 8000.
  - [ ] Zależności backendu są jawnie wymienione.
  - [ ] Testy obejmują odpowiedzi pozytywne i błędy API.
  - [ ] Testy można uruchomić jedną opisaną komendą.

## Ścieżka: `role:frontend-devops`

### 7. [Frontend] Formularz screeningu i prezentacja wyniku

- **Labels:** `role:frontend-devops`, `priority:high`, `type:frontend`
- **Opis:** Utwórz `frontend/app.py` z formularzem Streamlit obejmującym dane wymagane przez backend. Po wysłaniu formularza wywołuj `POST /predict`, pokazuj ryzyko, rekomendacje i komunikaty o błędach.
- **Kryteria akceptacji:**
  - [ ] Formularz zbiera 32 cechy bez identyfikatorów i diagnozy.
  - [ ] Payload używa nazw kolumn zgodnych ze schematem API.
  - [ ] Wynik jest prezentowany jako wartość procentowa i lista rekomendacji.
  - [ ] Obsłużone są timeout, niedostępne API i błędy odpowiedzi.
  - [ ] Widoczne jest zastrzeżenie, że aplikacja nie diagnozuje choroby.

### 8. [DevOps] Kontenery i uruchomienie usług przez Docker Compose

- **Labels:** `role:frontend-devops`, `priority:high`, `type:devops`
- **Opis:** Utwórz `frontend/Dockerfile`, `frontend/requirements.txt` i `docker-compose.yml`. Skonfiguruj trzy usługi: backend, frontend i MLflow, wspólną sieć Compose oraz trwały wolumen danych MLflow.
- **Kryteria akceptacji:**
  - [ ] Compose uruchamia backend na 8000, frontend na 8501 i MLflow na 5000.
  - [ ] Frontend komunikuje się z API przez `http://backend:8000`.
  - [ ] Dane MLflow są zachowywane w wolumenie.
  - [ ] `docker compose config` przechodzi poprawnie.
  - [ ] `docker compose up --build` uruchamia wszystkie trzy usługi.

### 9. [DevOps] Dokumentacja i konfiguracja repozytorium

- **Labels:** `role:frontend-devops`, `priority:medium`, `type:docs`
- **Opis:** Utwórz `.gitignore` i `README.md`. Opisz układ projektu, pobranie danych, trening, lokalne uruchomienie usług i uruchomienie przez Compose. Przygotuj `.github/ISSUE_TEMPLATE/task.md` do zgłaszania kolejnych prac zespołu.
- **Kryteria akceptacji:**
  - [ ] `.gitignore` wyklucza plik CSV z danymi, artefakty `.joblib`, środowiska wirtualne i pliki tymczasowe.
  - [ ] README podaje wymagane wersje i konkretne komendy uruchomienia.
  - [ ] README wyjaśnia adresy usług oraz wymagane miejsce na plik CSV.
  - [ ] Szablon Issue zawiera opis zadania, zakres plików i checklistę akceptacji.
