from pydantic import BaseModel, Field

# Define the input schema 
class HeartDiseaseInput(BaseModel):
    age: int = Field(..., ge= 0, le= 120)
    sex: int = Field(..., ge= 0, le= 1)
    cp: int = Field(..., ge= 0, le= 3)
    trestbps: int = Field(..., ge= 1, le= 300)
    chol: int = Field(..., ge= 1, le= 1000)
    fbs: int = Field(..., ge= 0, le= 1)
    restecg: int = Field(..., ge= 0, le= 2)
    thalach: int = Field(..., ge= 1, le= 300)
    exang: int = Field(..., ge= 0, le= 1)
    oldpeak: float = Field(..., ge= 0, le= 10)
    slope: int = Field(..., ge= 0, le= 2)
    ca: int = Field(..., ge= 0, le= 4)
    thal: int = Field(..., ge= 0, le= 3)

# Define the prediction response schema
class HeartDiseasePrediction(BaseModel):
    heart_disease: bool