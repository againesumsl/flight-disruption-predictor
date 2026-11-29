import streamlit as st
import pandas as pd
import joblib
import requests

st.sidebar.header("Model Information")

st.sidebar.write(
    "Production Model: Logistic Regression"
)

st.sidebar.write(
    "Target: Flight Disruption"
)

st.sidebar.write(
    "Dataset: BTS On-Time Performance"
)

st.set_page_config(
    page_title="FlightRisk AI",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ FlightRisk AI")

st.info(
    """
    FlightRisk AI predicts the probability that a
    scheduled domestic flight will experience
    significant disruption before departure.

    A disruption is defined as:
    • Cancellation
    • Arrival delay of 15+ minutes
    """
)

st.subheader(
    "Flight Disruption Risk Prediction"
)

st.write(
    "Enter flight information to predict "
    "the probability of disruption."
)

carrier = st.selectbox(
    "Carrier",
    ["AA", "DL", "UA", "WN"]
)

origin = st.text_input(
    "Origin Airport",
    "STL"
)

destination = st.text_input(
    "Destination Airport",
    "DFW"
)

dep_time = st.number_input(
    "Departure Time",
    value=900
)

arr_time = st.number_input(
    "Arrival Time",
    value=1130
)

elapsed_time = st.number_input(
    "Elapsed Time",
    value=150
)

distance = st.number_input(
    "Distance",
    value=550
)

day_of_week = st.selectbox(
    "Day of Week",
    [1,2,3,4,5,6,7]
)

month = st.selectbox(
    "Month",
    [1,2,3,4,5,6,7,8,9,10,11,12]
)

from pathlib import Path

MODEL_PATH = (
    Path(__file__).parent.parent
    / "models"
    / "flightrisk_model.pkl"
)

model = joblib.load(MODEL_PATH)

st.write("Dashboard loaded successfully")


if st.button("Predict Risk"):

    sample = pd.DataFrame({
        "OP_UNIQUE_CARRIER": [carrier],
        "ORIGIN": [origin],
        "DEST": [destination],
        "CRS_DEP_TIME": [dep_time],
        "CRS_ARR_TIME": [arr_time],
        "CRS_ELAPSED_TIME": [elapsed_time],
        "DISTANCE": [distance],
        "DAY_OF_WEEK": [day_of_week],
        "MONTH": [month]
    })

payload = {
    "carrier": carrier,
    "origin": origin,
    "destination": destination,
    "dep_time": int(dep_time),
    "arr_time": int(arr_time),
    "elapsed_time": int(elapsed_time),
    "distance": int(distance),
    "day_of_week": int(day_of_week),
    "month": int(month)
}

response = requests.post(
    "http://127.0.0.1:8000/predict",
    json=payload
)

probability = response.json()["risk_score"]

st.metric(
    "Disruption Risk",
    f"{probability:.1%}"
)

if probability < 0.30:
    st.success("LOW RISK")

elif probability < 0.60:
    st.warning("MODERATE RISK")

else:
    st.error("HIGH RISK")
