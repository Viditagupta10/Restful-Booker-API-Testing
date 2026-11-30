import pytest

from conftest import CREDENTIALS


@pytest.mark.smoke
def test_health_check(api):
    """TC-API-01 | Health check
    Steps: GET /ping
    Expected: 201 (as documented by the API)
    """
    assert api.request("GET", "/ping").status_code == 201


@pytest.mark.smoke
def test_token_created(api):
    """TC-API-02 | Create auth token
    Steps: POST /auth with valid credentials
    Expected: 200 with a non-empty token
    """
    response = api.request("POST", "/auth", json=CREDENTIALS)
    assert response.status_code == 200
    assert response.json()["token"]


@pytest.mark.negative
@pytest.mark.parametrize("body", [
    {"username": "admin", "password": "wrong"},
    {"username": "wrong", "password": "password123"},
    {},
], ids=["wrong-password", "wrong-user", "empty-body"])
def test_no_token_for_bad_credentials(api, body):
    """TC-API-03 | No token for invalid credentials
    Steps: POST /auth with invalid or missing credentials
    Expected: Response has no token and gives a reason
    """
    data = api.request("POST", "/auth", json=body).json()
    assert "token" not in data
    assert data["reason"] == "Bad credentials"


@pytest.mark.negative
@pytest.mark.xfail(strict=True, reason="Defect: invalid login returns 200 instead of 401")
def test_bad_credentials_status(api):
    """TC-API-04 | Status code for invalid login
    Steps: POST /auth with a wrong password
    Expected: 401 Unauthorized
    """
    body = {"username": "admin", "password": "wrong"}
    assert api.request("POST", "/auth", json=body).status_code == 401
