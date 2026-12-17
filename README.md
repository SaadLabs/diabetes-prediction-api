# Diabetes Prediction API

A REST API built with **FastAPI** to serve a trained **Random Forest
Classifier** for diabetes prediction. The API validates patient input
with Pydantic, applies the saved MinMaxScaler preprocessing artifact,
and returns predictions in JSON format.

> **Disclaimer:** This project is for educational purposes only. It is
> not intended for medical diagnosis or treatment.

## Features

-   Loads the trained Random Forest model and its saved preprocessing
    scaler.
-   Validates incoming patient data using Pydantic.
-   Provides endpoints for API status, model information, and diabetes
    prediction.
-   Returns predictions as JSON.
-   Exposes interactive API documentation through Swagger UI.

## Technologies

-   Python
-   FastAPI
-   Uvicorn
-   Scikit-learn
-   Pandas
-   NumPy
-   Joblib
-   Pydantic

## Project Structure

``` text
diabetes-prediction-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
├── models/
│   ├── random_forest.joblib
│   └── scaler.joblib
├── screenshots/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

``` bash
git clone https://github.com/SaadLabs/diabetes-prediction-api.git
cd diabetes-prediction-api
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate
```

**macOS / Linux:**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the API

From the project root directory, run:

``` bash
uvicorn app.main:app --reload
```

The API will be available at:

-   Base URL: `http://127.0.0.1:8000`
-   Swagger UI: `http://127.0.0.1:8000/docs`
-   ReDoc: `http://127.0.0.1:8000/redoc`

Keep the terminal running while making requests. Press `Ctrl+C` to stop
the server.

## API Endpoints

  -----------------------------------------------------------------------
  Method                  Endpoint                Description
  ----------------------- ----------------------- -----------------------
  GET                     `/`                     Returns an API welcome
                                                  message.

  GET                     `/health`               Checks API status and
                                                  whether the model and
                                                  scaler are loaded.

  GET                     `/model`                Returns information
                                                  about the deployed
                                                  model.

  POST                    `/predict`              Accepts patient
                                                  information and returns
                                                  a diabetes prediction.
  -----------------------------------------------------------------------

## Testing with cURL

Run these commands in a terminal while the API server is running.

### 1. Welcome endpoint

``` bash
curl http://127.0.0.1:8000/
```

### 2. Health check

``` bash
curl http://127.0.0.1:8000/health
```

### 3. Model information

``` bash
curl http://127.0.0.1:8000/model
```

### 4. Diabetes prediction

Create a file named `patient.json` with the following content:

``` json
{
  "age": 57,
  "sex": 1,
  "bmi": 25.6,
  "systolic_bp": 118,
  "diastolic_bp": 87,
  "fasting_glucose": 100,
  "hba1c": 4.7,
  "fasting_insulin": 22.1,
  "total_cholesterol": 160,
  "hdl": 51,
  "ldl": 30,
  "triglycerides": 107,
  "smoker": 0,
  "physically_active": 1,
  "family_history_diabetes": 0
}
```

Send the request:

``` bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  --data-binary "@patient.json"
```

**Windows PowerShell:** Use `curl.exe` instead of `curl` if PowerShell
resolves `curl` to its own alias.

### Example successful response

``` json
{
  "model": "Random Forest Classifier",
  "prediction": 0,
  "result": "No Diabetes"
}
```

The predicted class is `0` for No Diabetes and `1` for Diabetes.

## Input Validation and Error Handling

The `/predict` endpoint uses a Pydantic schema to validate incoming
patient data before passing it to the model.

Examples of validation rules include:

-   Age must be between 18 and 90.
-   Numeric measurements must be greater than zero.
-   Binary fields (`sex`, `smoker`, `physically_active`, and
    `family_history_diabetes`) must be either `0` or `1`.
-   Required fields must be provided.

Invalid or missing input fields are rejected with an HTTP
`422 Unprocessable Entity` response containing validation details.

## Model Information

-   **Model:** Random Forest Classifier
-   **Preprocessing:** MinMaxScaler
-   **Input features:** 15
-   **Artifacts:** `models/random_forest.joblib` and
    `models/scaler.joblib`

The model and scaler were trained and saved as part of the preceding
diabetes classification assignment. The saved scaler is applied to
incoming data before prediction.

## Screenshots

API testing screenshots are available in the
[`screenshots/`](screenshots/) directory.

## Disclaimer

This project is intended solely for learning and educational
demonstration. Its predictions are based on a synthetic dataset and must
not be used for real-world medical decisions, diagnosis, or treatment.
