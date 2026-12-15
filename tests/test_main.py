
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to DORA Demo App"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.json()

    assert "tasks" in data
    assert len(data["tasks"]) == 2
    assert data["tasks"][0]["title"] == "wrong title"  # This assertion is intentionally incorrect to demonstrate a failing test
