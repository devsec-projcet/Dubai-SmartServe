import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import ServiceRequest


@pytest.fixture()
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_request(client):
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


def test_get_all_requests(client):
    response = client.get("/api/v1/requests")
    assert response.status_code == 200
    assert "requests" in response.json()


def test_update_request_status(client):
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


def test_invalid_status(client):
    response = client.patch(
        "/api/v1/requests/999/status",
        params={"status": "Invalid"}
    )

    assert response.status_code == 400


def test_request_not_found(client):
    response = client.get("/api/v1/requests/999999")
    assert response.status_code == 404


def test_delete_request(client):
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


def test_request_persists_across_database_connections(client):
    create_response = client.post(
        "/api/v1/requests",
        json={
            "title": "Persistent Streetlight",
            "description": "Verify database persistence",
            "location": "Dubai Marina",
            "category": "Maintenance"
        }
    )

    assert create_response.status_code == 200

    request_id = create_response.json()["request"]["id"]

    # Verify using a separate SQLAlchemy session.
    db = next(app.dependency_overrides[get_db]())

    try:
        saved_request = db.get(ServiceRequest, request_id)
        assert saved_request is not None
        assert saved_request.title == "Persistent Streetlight"
    finally:
        db.close()

    response = client.get(f"/api/v1/requests/{request_id}")

    assert response.status_code == 200
    assert response.json()["request"]["title"] == "Persistent Streetlight"
