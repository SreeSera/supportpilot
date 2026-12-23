API = "/api/v1"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_get_missing_ticket_returns_404(client):
    response = client.get(f"{API}/tickets/99999")
    assert response.status_code == 404
    data = response.json()
    assert data["code"] == "TICKET_NOT_FOUND"
    assert data["message"] == "Ticket 99999 not found"


def test_create_ticket_missing_message_returns_422(client):
    response = client.post(f"{API}/tickets", json={"customer": "Sree"})
    assert response.status_code == 422
    data = response.json()
    assert data["code"] == "VALIDATION_ERROR"
    assert any(d["field"] == "body.message" for d in data["details"])


def test_list_tickets_starts_empty(client):
    response = client.get(f"{API}/tickets")
    assert response.status_code == 200
    assert response.json() == []


def test_get_existing_ticket_returns_ticket(client):
    created = client.post(
        f"{API}/tickets", json={"customer": "Sree", "message": "Hello"}
    ).json()
    response = client.get(f"{API}/tickets/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_ticket_with_non_integer_id_returns_422(client):
    response = client.get(f"{API}/tickets/abc")
    assert response.status_code == 422


def test_create_ticket_successfully(client):
    payload = {"customer": "Sree", "message": "Test message"}
    response = client.post(f"{API}/tickets", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["customer"] == payload["customer"]
    assert data["message"] == payload["message"]
    assert data["status"] == "open"
    assert isinstance(data["id"], int)


def test_created_ticket_appears_in_list(client):
    client.post(f"{API}/tickets", json={"customer": "Anu", "message": "Late order"})
    tickets = client.get(f"{API}/tickets").json()
    assert len(tickets) == 1
    assert tickets[0]["customer"] == "Anu"


def test_response_has_request_id_header(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert "x-request-id" in response.headers
    assert len(response.headers["x-request-id"]) == 12


def test_request_id_from_caller_is_kept(client):
    response = client.get("/health", headers={"X-Request-ID": "my-test-123"})
    assert response.headers["x-request-id"] == "my-test-123"


def test_unknown_url_uses_error_shape(client):
    response = client.get(f"{API}/does-not-exist")
    assert response.status_code == 404
    assert response.json()["code"] == "NOT_FOUND"


def test_wrong_method_uses_error_shape(client):
    response = client.delete(f"{API}/tickets")
    assert response.status_code == 405
    assert response.json()["code"] == "METHOD_NOT_ALLOWED"
