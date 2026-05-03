import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from httpx import AsyncClient, ASGITransport
from faker import Faker
from main import app, db

fake = Faker()

@pytest.fixture(autouse=True)
def clear_db():
    db.clear()
    yield
    db.clear()

@pytest.mark.asyncio
async def test_create_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        payload = {"username": fake.user_name(), "age": fake.random_int(min=19, max=80)}
        response = await ac.post("/users", json=payload)
    assert response.status_code == 201
    assert response.json()["username"] == payload["username"]

@pytest.mark.asyncio
async def test_get_existing_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        created = (await ac.post("/users", json={"username": fake.user_name(), "age": 25})).json()
        response = await ac.get(f"/users/{created['id']}")
    assert response.status_code == 200

@pytest.mark.asyncio
async def test_get_nonexistent_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/users/99999")
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_delete_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        created = (await ac.post("/users", json={"username": fake.user_name(), "age": 30})).json()
        response = await ac.delete(f"/users/{created['id']}")
    assert response.status_code == 204

@pytest.mark.asyncio
async def test_delete_nonexistent_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.delete("/users/99999")
    assert response.status_code == 404
