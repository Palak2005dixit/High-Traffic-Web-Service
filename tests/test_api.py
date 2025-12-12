import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_process_endpoint():
    response = client.get("/process?item=test")
    assert response.status_code == 200
    assert "status" in response.json()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
# API unit tests
