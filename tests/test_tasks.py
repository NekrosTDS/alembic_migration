from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_existing_task():
    resp = client.get("/tasks/10")
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 10


def test_get_missing_task():
    resp = client.get("/tasks/999")
    assert resp.status_code == 404


def test_task_id_too_large():
    resp = client.get("/tasks/2000")
    assert resp.status_code == 422
    assert "task_id is too large" in resp.json().get("detail", "")

