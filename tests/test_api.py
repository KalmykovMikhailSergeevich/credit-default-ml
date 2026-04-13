import pytest
from app.api import app

@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_predict(client):
    payload = {
        "features": [20000, 2, 2, 1, 24, -1, -1, 0, 0, 0, 0,
                     3913, 3102, 689, 0, 0, 0,
                     0, 689, 0, 0, 0, 0]
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    assert "prediction" in response.json
    assert "probability" in response.json