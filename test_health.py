from app import app


def test_health_returns_200():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200


def test_health_returns_expected_json():
    client = app.test_client()
    response = client.get("/health")

    assert response.get_json() == {"status": "ok"}