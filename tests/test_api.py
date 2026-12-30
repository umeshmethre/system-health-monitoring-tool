
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == (
        "System Health Monitoring API is running"
    )


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_history_endpoint():
    response = client.get("/history")

    assert response.status_code == 200
    assert "total_records" in response.json()
    assert "history" in response.json()


def test_diagnostics_endpoint():
    response = client.get("/diagnostics")

    assert response.status_code == 200

    result = response.json()

    assert "application" in result
    assert "system" in result
    assert "database" in result
