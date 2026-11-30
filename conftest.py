import copy

import pytest
import requests

BOOKING = {
    "firstname": "Test",
    "lastname": "Tester",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-15"},
    "additionalneeds": "Breakfast",
}
# public demo credentials from the Restful-Booker documentation
CREDENTIALS = {"username": "admin", "password": "password123"}


class Api:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def request(self, method, path, **kwargs):
        kwargs.setdefault("timeout", 30)
        return self.session.request(method, self.base_url + path, **kwargs)


def pytest_addoption(parser):
    parser.addoption("--api-url", default="https://restful-booker.herokuapp.com")


@pytest.fixture(scope="session")
def api(request):
    return Api(request.config.getoption("--api-url"))


@pytest.fixture(scope="session")
def auth(api):
    response = api.request("POST", "/auth", json=CREDENTIALS)
    assert response.status_code == 200
    return {"Cookie": f"token={response.json()['token']}"}


@pytest.fixture
def payload():
    return copy.deepcopy(BOOKING)


@pytest.fixture
def booking(api, auth, payload):
    """Create a fresh booking for a test and delete it afterwards."""
    response = api.request("POST", "/booking", json=payload)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield booking_id, payload
    api.request("DELETE", f"/booking/{booking_id}", headers=auth)
