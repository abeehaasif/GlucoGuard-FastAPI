
from fastapi import FastAPI
import pandas as pd

from app.model_loader import model, scaler
from app.schemas import PatientData

app = FastAPI(
    title="GlucoGuard",
    description="AI-Powered Diabetes Prediction API",
    version="1.0"
)


# welcome endpoint - GlucoGuard
@app.get("/")
def home():
    return {"message": "Hi! I am GlucoGuard, a Diabetes Prediction API. Feel free to test yourself!"}


# health check endpoint
@app.get("/health")
def health():
    return {"status": "GlucoGuard API is running"}


# model information endpoint
@app.get("/model")
def model_info():
    return {
        "model_name": type(model).__name__,
        "project_name": "GlucoGuard",
        "task": "Diabetes Classification",
        "status": "Loaded successfully" if model is not None else "Not loaded"
    }


# diabetes prediction endpoint
@app.post("/predict")

def predict(patient: PatientData):

    # convert patient data into a dataFrame
    data = pd.DataFrame([patient.model_dump()])

    # apply the saved Min-Max Scaler
    scaled_data = scaler.transform(data)

    # generate prediction using model
    prediction = model.predict(scaled_data)[0]

    # return prediction result
    return {
        "project_name": "GlucoGuard",
        "model_name": type(model).__name__,
        "prediction": {
            "class": int(prediction),
            "label": "Diabetes" if prediction == 1 else "No Diabetes"
        },
        "message": (
            "GlucoGuard predicts: you are diabetic."
            if prediction == 1
            else "GlucoGuard predicts: you are not diabetic."
        )
    }