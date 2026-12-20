from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "PiPulse is running"}

def test_stats_has_all_readings():
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "CPU" in data
    assert "RAM" in data
    assert "Disk" in data

def test_one_stat():
    response = client.get("/stats/RAM")
    assert response.status_code == 200
    assert "RAM" in response.json()

def test_unknown_stat_returns_404():
    response = client.get("/stats/GPU")
    assert response.status_code == 404