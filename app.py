from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import joblib

# Initialize FastAPI
app = FastAPI(title="Aircraft Engine Failure Prediction API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your frontend
    allow_methods=["*"],
    allow_headers=["*"]
)

# Load trained model and scaler
try:
    model = joblib.load("model/failure_model.pkl")
    scaler = joblib.load("model/scaler.pkl")
except Exception as e:
    print("Error loading model/scaler:", e)
    model = None
    scaler = None

@app.get("/")
def home():
    return {"message": "Aircraft Failure Prediction API is running"}

# Batch CSV prediction
@app.post("/predict_csv")
async def predict_csv(file: UploadFile = File(...)):
    if model is None or scaler is None:
        raise HTTPException(status_code=500, detail="Model or scaler not loaded.")

    try:
        # Read CSV
        df = pd.read_csv(file.file)

        # Ensure component_id exists
        if "component_id" not in df.columns:
            raise HTTPException(status_code=400, detail="CSV must include 'component_id' column.")

        # Select only numeric sensor columns
        sensor_cols = df.select_dtypes(include=np.number).columns.tolist()
        if not sensor_cols:
            raise HTTPException(status_code=400, detail="No numeric sensor columns found.")

        X = df[sensor_cols].values
        X_scaled = scaler.transform(X)
        preds = model.predict(X_scaled)

        df['predicted_remaining_life'] = preds

        # Return only component_id and prediction
        return df[['component_id', 'predicted_remaining_life']].to_dict(orient="records")

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing CSV: {e}")