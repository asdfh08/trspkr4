import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fastapi.testclient import TestClient
from main import app, db

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    db.clear()
    yield
    db.clear()

def test_create_user():
    response = client.post("/users", json={"username": "alice", "age": 25})
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "alice"
    assert data["age"] == 25
    assert "id" in data

def test_get_user():
    created = client.post("/users", json={"username": "bob", "age": 30}).json()
    response = client.get(f"/users/{created['id']}")
    assert response.status_code == 200
    assert response.json()["username"] == "bob"

def test_get_user_not_found():
    response = client.get("/users/9999")
    assert response.status_code == 404

def test_delete_user():
    created = client.post("/users", json={"username": "charlie", "age": 22}).json()
    response = client.delete(f"/users/{created['id']}")
    assert response.status_code == 204

def test_delete_user_not_found():
    response = client.delete("/users/9999")
    assert response.status_code == 404
