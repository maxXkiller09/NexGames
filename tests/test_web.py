from fastapi.testclient import TestClient

from app.web.app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_games_catalogue():
    response = client.get("/api/games")
    assert response.status_code == 200
    assert len(response.json()["games"]) == 12


def test_mini_app():
    response = client.get("/app")
    assert response.status_code == 200
    assert "NexGames" in response.text
