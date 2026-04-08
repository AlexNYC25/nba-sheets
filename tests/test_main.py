import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.routers import players as players_router


@pytest.fixture(autouse=True)
def reset_player_store():
    """Reset the in-memory store before every test."""
    players_router.reset_store()
    yield
    players_router.reset_store()


client = TestClient(app)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_players_empty():
    response = client.get("/players/")
    assert response.status_code == 200
    assert response.json() == []


def test_create_player():
    payload = {
        "name": "LeBron James",
        "team": "Los Angeles Lakers",
        "position": "SF",
        "jersey_number": 23,
    }
    response = client.post("/players/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == payload["name"]
    assert data["team"] == payload["team"]
    assert data["position"] == payload["position"]
    assert data["jersey_number"] == payload["jersey_number"]


def test_get_player():
    payload = {
        "name": "Stephen Curry",
        "team": "Golden State Warriors",
        "position": "PG",
        "jersey_number": 30,
    }
    created = client.post("/players/", json=payload).json()
    response = client.get(f"/players/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_player_not_found():
    response = client.get("/players/999")
    assert response.status_code == 404


def test_update_player():
    payload = {
        "name": "Kevin Durant",
        "team": "Phoenix Suns",
        "position": "SF",
        "jersey_number": 35,
    }
    created = client.post("/players/", json=payload).json()
    update = {"team": "Brooklyn Nets"}
    response = client.put(f"/players/{created['id']}", json=update)
    assert response.status_code == 200
    assert response.json()["team"] == "Brooklyn Nets"


def test_delete_player():
    payload = {
        "name": "Giannis Antetokounmpo",
        "team": "Milwaukee Bucks",
        "position": "PF",
        "jersey_number": 34,
    }
    created = client.post("/players/", json=payload).json()
    response = client.delete(f"/players/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/players/{created['id']}").status_code == 404
