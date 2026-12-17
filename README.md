
# Diabetes Prediction API

A REST API built with FastAPI to serve a trained Random Forest diabetes classification model.

## Technologies
- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- Joblib
- Pydantic

## Installation

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app.main:app --reload
```

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API welcome message |
| GET | /health | Health check |
| GET | /model | Model information |
| POST | /predict | Diabetes prediction |

## API Documentation

Visit:

http://127.0.0.1:8000/docs

## Model

Random Forest Classifier with MinMaxScaler preprocessing.

The model uses 15 input features.

## Disclaimer

This project is for educational purposes only.
It is not intended for real medical diagnosis.
