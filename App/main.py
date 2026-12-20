
# Import required libraries
from pathlib import Path
import joblib
import pandas as pd

# Import FastAPI
from fastapi import FastAPI

# Import Pydantic schemas
from App.schemas import HeartDiseaseInput, HeartDiseasePrediction


# Define the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the model file path
MODEL_PATH = BASE_DIR / "Model" / "heart_model.joblib"

# Load the trained Logistic Regression model
model = joblib.load(MODEL_PATH)


# Create FastAPI application
app = FastAPI(
    title="Heart Disease Prediction API",
    description="An API for predicting heart disease using Logistic Regression.",
    version="1.0.0"
)


# Define the model input features
FEATURES = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal"
]


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Heart Disease Prediction API is running successfully!"
    }


# Model information endpoint
@app.get("/info")
def model_info():
    return {
        "model_name": "Logistic Regression",
        "model_type": "Binary Classification",
        "framework": "Scikit-learn",
        "features": FEATURES,
        "target": "Heart Disease (0 = No, 1 = Yes)"
    }


# Heart disease prediction endpoint
@app.post("/predict", response_model=HeartDiseasePrediction)
def predict_heart_disease(data: HeartDiseaseInput):

    # Convert input data into a Pandas DataFrame
    input_df = pd.DataFrame(
        [data.model_dump()],
        columns=FEATURES
    )

    # Make prediction using the trained model
    prediction = model.predict(input_df)[0]

    # Return the prediction result
    return HeartDiseasePrediction(
        heart_disease=bool(prediction)
    )

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Heart Disease Prediction API",
        "status": "running",
        "documentation": "/docs",
        "health_check": "/health"
    }