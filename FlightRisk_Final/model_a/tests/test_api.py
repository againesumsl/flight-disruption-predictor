from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "FlightRisk AI API Running"
    }


def test_prediction():

    payload = {
        "carrier": "AA",
        "origin": "STL",
        "destination": "DFW",
        "dep_time": 900,
        "arr_time": 1130,
        "elapsed_time": 150,
        "distance": 550,
        "day_of_week": 3,
        "month": 1
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert "risk_score" in data

    assert 0 <= data["risk_score"] <= 1