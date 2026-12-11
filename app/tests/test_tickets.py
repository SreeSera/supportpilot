from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_get_missing_ticket_returns_404():
    response = client.get("/tickets/99999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Ticket not found"}


def test_create_ticket_missing_message_returns_422():
    response = client.post("/tickets", json={"customer": "Sree"})
    assert response.status_code == 422


def test_list_tickets_returns_a_list():
    response = client.get("/tickets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_existing_ticket_returns_ticket():
    response = client.get("/tickets/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_ticket_with_non_integer_id_returns_422():
    response = client.get("/tickets/abc")
    assert response.status_code == 422


def test_create_ticket_successfully():
    payload = {"customer": "Sree", "message": "Test message"}
    response = client.post("/tickets", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["customer"] == payload["customer"]
    assert data["message"] == payload["message"]
    assert data["status"] == "open"
    assert isinstance(data["id"], int)
