from app import app


def test_home_endpoint():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 201
    assert response.get_json()["status"] == "success"


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_users_endpoint():
    client = app.test_client()

    response = client.get("/api/users")
    users = response.get_json()

    assert response.status_code == 200
    assert len(users) == 2
    assert users[0]["name"] == "Vaisakh"


def test_unknown_endpoint():
    client = app.test_client()

    response = client.get("/unknown")

    assert response.status_code == 404


def test_version_endpoint():
    client = app.test_client()

    response = client.get("/api/version")
    data = response.get_json()

    assert response.status_code == 200
    assert data["version"] == "1.0.0"
