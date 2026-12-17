
from pathlib import Path
import joblib
import pandas as pd

from fastapi import FastAPI
from app.schemas import PatientData


# Locate the project's root directory
ROOT_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT_DIR / "models"

# Load trained model and scaler
model = joblib.load(MODEL_DIR / "random_forest.joblib")
scaler = joblib.load(MODEL_DIR / "scaler.joblib")


FEATURE_COLUMNS = [
    "age", "sex", "bmi", "systolic_bp", "diastolic_bp",
    "fasting_glucose", "hba1c", "fasting_insulin",
    "total_cholesterol", "hdl", "ldl", "triglycerides",
    "smoker", "physically_active", "family_history_diabetes"
]


app = FastAPI(
    title="Diabetes Prediction API",
    description="API for diabetes classification using Random Forest",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Diabetes Prediction API",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "scaler_loaded": scaler is not None
    }


@app.get("/model")
def model_info():
    return {
        "model_name": "Random Forest Classifier",
        "algorithm": "RandomForestClassifier",
        "number_of_features": len(FEATURE_COLUMNS),
        "preprocessing": "MinMaxScaler",
        "accuracy": 1.0,
        "status": "Loaded"
    }


@app.post("/predict")
def predict(patient: PatientData):

    patient_data = patient.model_dump()

    input_df = pd.DataFrame(
        [patient_data],
        columns=FEATURE_COLUMNS
    )

    scaled_data = scaler.transform(input_df)

    prediction = int(model.predict(scaled_data)[0])

    result = "Diabetes" if prediction == 1 else "No Diabetes"

    return {
        "model": "Random Forest Classifier",
        "prediction": prediction,
        "result": result
    }
