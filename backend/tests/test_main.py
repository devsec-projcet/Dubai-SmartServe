from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_request():
    response = client.post(
        "/api/v1/requests",
        json={
            "title": "Broken Streetlight",
            "description": "Streetlight is not working",
            "location": "Dubai Marina",
            "category": "Maintenance"
        }
    )

    assert response.status_code == 200
    assert response.json()["request"]["title"] == "Broken Streetlight"


def test_get_all_requests():
    response = client.get("/api/v1/requests")
    assert response.status_code == 200
    assert "requests" in response.json()


def test_update_request_status():
    create_response = client.post(
        "/api/v1/requests",
        json={
            "title": "Road Damage",
            "description": "Road needs repair",
            "location": "Dubai Marina",
            "category": "Road Maintenance"
        }
    )

    request_id = create_response.json()["request"]["id"]

    response = client.patch(
        f"/api/v1/requests/{request_id}/status",
        params={"status": "In Progress"}
    )

    assert response.status_code == 200
    assert response.json()["request"]["status"] == "In Progress"


def test_invalid_status():
    response = client.patch(
        "/api/v1/requests/999/status",
        params={"status": "Invalid"}
    )

    assert response.status_code == 400


def test_request_not_found():
    response = client.get("/api/v1/requests/999999")
    assert response.status_code == 404


def test_delete_request():
    create_response = client.post(
        "/api/v1/requests",
        json={
            "title": "Test Request",
            "description": "Request created for delete testing",
            "location": "Dubai Marina",
            "category": "Maintenance"
        }
    )

    request_id = create_response.json()["request"]["id"]

    delete_response = client.delete(
        f"/api/v1/requests/{request_id}"
    )

    assert delete_response.status_code == 200

    get_response = client.get(
        f"/api/v1/requests/{request_id}"
    )

    assert get_response.status_code == 404
