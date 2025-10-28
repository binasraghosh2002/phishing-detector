from fastapi import FastAPI, Query
from pydantic import BaseModel
import joblib
import numpy as np
from utils import extract_features

# Initialize app
app = FastAPI(title="URL Phishing Detection API")

# Load trained model
model = joblib.load("phishing_model.pkl")

# Define input schema
class URLItem(BaseModel):
    url: str

@app.get("/")
def home():
    return {"message": "Welcome to the Phishing URL Detection API 🚀"}

@app.post("/predict")
def predict_url(item: URLItem):
    url = item.url
    features = extract_features(url)

    # Make prediction
    prediction = model.predict(features)[0]
    result = "Phishing URL 🚨" if prediction == 1 else "Legitimate URL ✅"

    return {"url": url, "prediction": result}
