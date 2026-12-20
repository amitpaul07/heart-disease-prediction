# Heart Disease Prediction API

A Machine Learning API that predicts the possibility of heart disease using a trained Logistic Regression model.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- FastAPI
- Pydantic
- Docker
- Render

## Project Structure

```text
Heart-Disease-Prediction/
│
├── App/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── Model/
│   └── heart_model.joblib
│
├── Dataset/
│   └── heart.csv
│
├── Notebooks/
│   └── model_training.ipynb
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| GET | `/info` | Get model information |
| POST | `/predict` | Predict heart disease |

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Open Swagger documentation:

```text
http://localhost:8000/docs
```

## Docker

Build the Docker image:

```bash
docker-compose build
```

Run the container:

```bash
docker-compose up
```

## Live Deployment

Render URL: https://heart-disease-prediction-mtme.onrender.com/

API Documentation: https://heart-disease-prediction-mtme.onrender.com/docs

## Model Performance

Logistic Regression test results:

- Accuracy: 75.85%
- Precision: 73.33%
- Recall: 83.02%
- F1 Score: 77.88%
- ROC-AUC: 85.21%

## Disclaimer

This project is developed for educational and machine learning practice purposes only. Its predictions are not a substitute for professional medical diagnosis.