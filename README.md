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

## 7. Testing Using cURL

All required API tests were performed using `curl.exe` in Windows PowerShell. Screenshots of the corresponding test results are linked below.

### Test 1: Check API Health

```powershell
curl.exe http://127.0.0.1:8000/health
```

**Evidence:** [3 health.png](screenshots/3%20health.png)

### Test 2: Retrieve Model Information

```powershell
curl.exe http://127.0.0.1:8000/model
```

**Evidence:** [4 model info.png](screenshots/4%20model%20info.png)

### Test 3: Submit Patient Data – No Diabetes

```powershell
curl.exe --% -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d "{\"age\":57,\"sex\":1,\"bmi\":25.6,\"systolic_bp\":118,\"diastolic_bp\":87,\"fasting_glucose\":100,\"hba1c\":4.7,\"fasting_insulin\":22.1,\"total_cholesterol\":160,\"hdl\":51,\"ldl\":30,\"triglycerides\":107,\"smoker\":0,\"physically_active\":1,\"family_history_diabetes\":0}"
```

Expected prediction: `0 – No Diabetes`

**Evidence:** [5 test case no diabetes.png](screenshots/5%20test%20case%20no%20diabetes.png)

### Test 4: Submit Patient Data – Diabetes

```powershell
curl.exe --% -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d "{\"age\":57,\"sex\":1,\"bmi\":25.6,\"systolic_bp\":118,\"diastolic_bp\":87,\"fasting_glucose\":150,\"hba1c\":7.2,\"fasting_insulin\":22.1,\"total_cholesterol\":160,\"hdl\":51,\"ldl\":30,\"triglycerides\":107,\"smoker\":0,\"physically_active\":0,\"family_history_diabetes\":1}"
```

Expected prediction: `1 – Diabetes`

**Evidence:** [6 test case yes diabetes.png](screenshots/6%20test%20case%20yes%20diabetes.png)

### Test 5: Invalid Input Value

An invalid age value of `-5` was submitted to test Pydantic validation.

Expected result: HTTP `422 Unprocessable Entity`.

**Evidence:** [7 test case age = -5.png](screenshots/7%20test%20case%20age%20%3D%20-5.png)

### Test 6: Missing Input Field

The required `hdl` field was omitted from the prediction request.

Expected result: HTTP `422 Unprocessable Entity`, indicating a missing required field.

**Evidence:** [8 test case missing value = hdl.png](screenshots/8%20test%20case%20missing%20value%20%3D%20hdl.png)

### Application Execution Evidence

- [1 start app.png](screenshots/1%20start%20app.png) – Application startup.
- [2 welcome.png](screenshots/2%20welcome.png) – Welcome endpoint response.

All screenshots are available in the [Assignment 2 Screenshots folder](https://github.com/abeehaasif/GlucoGuard-FastAPI/tree/main/screenshots).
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