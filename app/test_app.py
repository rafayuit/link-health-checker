import pytest
from unittest.mock import patch, MagicMock
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as c:
        yield c


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_check_returns_list(client):
    mock_response = MagicMock()
    mock_response.status_code = 200
    with patch("app.requests.get", return_value=mock_response):
        response = client.get("/check")
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)
        assert len(data) > 0


def test_check_url_down_on_exception(client):
    with patch("app.requests.get", side_effect=Exception("timeout")):
        response = client.get("/check")
        assert response.status_code == 200
        data = response.get_json()
        for item in data:
            assert item["status"] == "down"


def test_check_single_url(client):
    mock_response = MagicMock()
    mock_response.status_code = 200
    with patch("app.requests.get", return_value=mock_response):
        response = client.get("/check/example.com")
        assert response.status_code == 200
        data = response.get_json()
        assert data["status"] == "up"
