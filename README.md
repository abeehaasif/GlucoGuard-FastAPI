# Assignment 2 – Serve a Machine Learning Model Using FastAPI

**Project: GlucoGuard – Diabetes Prediction API**

## 1. Project Overview

This project demonstrates how to deploy a trained machine learning model as a REST API using FastAPI.

The Random Forest Classifier developed in Assignment 1 is integrated into a FastAPI application (as it was the highest performing model) to predict diabetes based on patient health information.

The API loads the saved model and its corresponding Min-Max Scaler, validates incoming patient data using Pydantic, preprocesses the input, and returns a prediction in JSON format.

Technologies Used
- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Pydantic
- Git and GitHub

## 2. Assignment Evidence

All screenshots demonstrating application execution and successful API testing are available in the GitHub repository:

**[View Assignment 2 – Screenshots and Testing Evidence](https://github.com/abeehaasif/GlucoGuard-FastAPI/tree/main/screenshots)**

The folder contains evidence of:
- Application startup
- Welcome and health endpoints
- Deployed model information
- Diabetes and No Diabetes predictions
- Invalid input validation
- Missing input field validation


## 3. Project Structure

```text
GlucoGuard_FastAPI/
│
├── app/
│   ├── __init__.py
│   ├── glucoGuard.py
│   ├── model_loader.py
│   ├── schemas.py
│   └── test_api.py
│
├── models/
│   ├── diabetes_model_randomForest.pkl
│   └── scaler.pkl
│
├── screenshots/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Model and Preprocessing

The project uses the best-performing model selected in Assignment 1:

| Component | Description |
|---|---|
| Model | Random Forest Classifier |
| Task | Binary Classification |
| Input Features | 15 |
| Preprocessing | Min-Max Scaling |
| Model File | `diabetes_model_randomForest.pkl` |
| Scaler File | `scaler.pkl` |

The saved scaler transforms incoming patient data using the same preprocessing approach used during model training.

The API returns one of two classes:

- `0` – No Diabetes
- `1` – Diabetes

## 5. Installation Instructions

### Step 1: Clone the repository

```bash
git clone https://github.com/abeehaasif/GlucoGuard-FastAPI.git
cd GlucoGuard-FastAPI
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the FastAPI application

```bash
python -m uvicorn app.glucoGuard:app --reload
```

The API will run at:

`http://127.0.0.1:8000`


## 6. API Endpoints

The application provides the following endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message |
| GET | `/health` | Checks API health status |
| GET | `/model` | Returns deployed model information |
| POST | `/predict` | Accepts patient data and returns a prediction |

### 6.1 Welcome Endpoint

**GET /**

Returns a welcome message confirming that the GlucoGuard API is accessible.

### 6.2 Health Check Endpoint

**GET /health**

Returns the current API status.

Example response:

```json
{
  "status": "GlucoGuard API is running"
}
```

### 6.3 Model Information Endpoint

**GET /model**

Returns information about the deployed machine learning model, including its name, project name, classification task, and loading status.

### 6.4 Prediction Endpoint

**POST /predict**

Accepts patient information in JSON format and returns the predicted diabetes class.

The request contains 15 features:

`age`, `sex`, `bmi`, `systolic_bp`, `diastolic_bp`, `fasting_glucose`, `hba1c`, `fasting_insulin`, `total_cholesterol`, `hdl`, `ldl`, `triglycerides`, `smoker`, `physically_active`, `family_history_diabetes`.

Example JSON response:

```json
{
  "project_name": "GlucoGuard",
  "model_name": "RandomForestClassifier",
  "prediction": {
    "class": 0,
    "label": "No Diabetes"
  },
  "message": "GlucoGuard predicts: you are not diabetic."
}
```

## 7. Testing Using cURL - Evidence

The GlucoGuard FastAPI application was tested to verify server startup, endpoint functionality, model information retrieval, prediction results, and input validation.

### 7.1 Application Startup
The FastAPI server was successfully started using Uvicorn.

![FastAPI Application Startup](screenshots/1%20start%20app.png)

### 7.2 Welcome Endpoint (GET /)
Verified that the root endpoint responds successfully with a welcome message.

![Welcome Endpoint](screenshots/2%20welcome.png)

### 7.3 Health Check (GET /health)
Verified that the API is running and responding successfully.

![Health Check](screenshots/3%20health.png)

### 7.4 Model Information (GET /model)
Retrieved information about the deployed machine learning model, including its automatically detected model name and loading status.

![Model Information](screenshots/4%20model%20info.png)

### 7.5 Prediction Testing (POST /predict)

**Test Case 1: No Diabetes**

Submitted valid patient data and verified the prediction for the non-diabetic class (0).

![No Diabetes Prediction](screenshots/5%20test%20case%20no%20diabetes.png)

**Test Case 2: Diabetes**

Submitted valid patient data and verified the prediction for the diabetic class (1).

![Diabetes Prediction](screenshots/6%20test%20case%20yes%20diabetes.png)

### 7.6 Input Validation Testing

**Test Case 3: Invalid Age**

Submitted an invalid age value of -5 to verify input validation.

![Invalid Age](screenshots/7%20test%20case%20age%20%3D%20-5.png)

**Test Case 4: Missing Required Value**

Submitted a prediction request without the required HDL field to verify missing-field validation.

![Missing HDL Value](screenshots/8%20test%20case%20missing%20value%20%3D%20hdl.png)

### Testing Summary

All eight screenshots document the application startup, endpoint functionality, successful diabetes predictions, and input validation tests. The tests demonstrate the functionality of the GlucoGuard API and its integration with the trained Random Forest model.

## 8. Input Validation and Error Handling

Pydantic schemas are used to validate incoming patient information before prediction.

Validation covers:

- Required input fields.
- Age range validation.
- Positive values for applicable health measurements.
- Binary values for categorical inputs.

Invalid values and missing fields are rejected with HTTP 422 validation responses.

## 9. GitHub Repository

**Repository:**  
https://github.com/abeehaasif/GlucoGuard-FastAPI

---

**Note:** This project was developed for academic purposes. Its predictions are intended for demonstration and should not be considered a medical diagnosis.