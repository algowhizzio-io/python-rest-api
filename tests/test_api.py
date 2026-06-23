from fastapi.testclient import TestClient

from main import app


# TestClient lets us call the FastAPI app without starting Uvicorn.
client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_get_students():
    response = client.get("/students")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_student():
    response = client.post(
        "/students",
        json={
            "name": "CI Test Student",
            "email": "ci-test-student@example.com",
            "age": 18,
            "course": "Python",
            "is_active": True,
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "ci-test-student@example.com"


def test_validation_error_returns_400():
    response = client.post(
        "/students",
        json={
            "name": "Invalid Student",
            "email": "not-an-email",
            "age": 3,
            "course": "Python",
        },
    )

    assert response.status_code == 400
