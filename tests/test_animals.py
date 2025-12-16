from fastapi.testclient import TestClient
from main import app
from Models.models import Animal
import routes as animals_module

client = TestClient(app)

def test_get_existing_animal():
    resp = client.get("/animals/1")
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 1
    assert "health_status" in data


def test_get_missing_animal():
    resp = client.get("/animals/999")
    assert resp.status_code == 404


def test_negative_age_animal():
    # вставим временно запись с отрицательным возрастом
    animals_module._fake_db[3] = Animal(id=3, name='BadAge', age=-1, adopted=False, health_status='unknown')
    resp = client.get("/animals/3")
    assert resp.status_code == 400
    # очистим
    animals_module._fake_db.pop(3, None)

