from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

from pathlib import Path

app = FastAPI(
    title="FlightRisk AI API"
)

MODEL_PATH = (
    Path(__file__).parent.parent
    / "models"
    / "flightrisk_model.pkl"
)

model = joblib.load(MODEL_PATH)


class FlightInput(BaseModel):
    carrier: str
    origin: str
    destination: str
    dep_time: int
    arr_time: int
    elapsed_time: int
    distance: int
    day_of_week: int
    month: int


@app.get("/")
def home():

    return {
        "message": "FlightRisk AI API Running"
    }


@app.post("/predict")
def predict(data: FlightInput):

    sample = pd.DataFrame({
        "OP_UNIQUE_CARRIER": [data.carrier],
        "ORIGIN": [data.origin],
        "DEST": [data.destination],
        "CRS_DEP_TIME": [data.dep_time],
        "CRS_ARR_TIME": [data.arr_time],
        "CRS_ELAPSED_TIME": [data.elapsed_time],
        "DISTANCE": [data.distance],
        "DAY_OF_WEEK": [data.day_of_week],
        "MONTH": [data.month]
    })

    probability = (
        model.predict_proba(sample)[0][1]
    )

    return {
        "risk_score": float(probability)
    }