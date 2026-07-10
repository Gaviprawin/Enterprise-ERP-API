from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_api():

    response = client.get("/health/")

    assert response.status_code == 200

    assert "application" in response.json()

    assert "database" in response.json()