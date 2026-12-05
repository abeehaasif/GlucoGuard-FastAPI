import joblib

# load the trained random forest model - the best performing model out of 3
model = joblib.load("models/diabetes_model_randomForest.pkl")

# load the min-max scaler to preprocess patient data
# using the same scaling applied in model training script
scaler = joblib.load("models/scaler.pkl")

print("GlucoGuard Model and Scaler Loaded Successfully!")