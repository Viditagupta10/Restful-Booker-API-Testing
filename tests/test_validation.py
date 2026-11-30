import pytest


def create_and_cleanup(api, auth, payload):
    response = api.request("POST", "/booking", json=payload)
    if response.status_code == 200:
        api.request("DELETE", f"/booking/{response.json()['bookingid']}", headers=auth)
    return response


@pytest.mark.negative
@pytest.mark.xfail(strict=True, reason="Defect: missing required field returns 500 instead of 400")
@pytest.mark.parametrize("field", ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"])
def test_missing_required_field(api, auth, payload, field):
    """TC-API-16 | Missing required field
    Steps: POST /booking without one required field
    Expected: 400 Bad Request
    """
    del payload[field]
    assert create_and_cleanup(api, auth, payload).status_code == 400


@pytest.mark.negative
@pytest.mark.xfail(strict=True, reason="Defect: negative price is accepted")
def test_negative_price(api, auth, payload):
    """TC-API-17 | Negative price
    Steps: POST /booking with totalprice = -100
    Expected: 400 Bad Request
    """
    payload["totalprice"] = -100
    assert create_and_cleanup(api, auth, payload).status_code == 400


@pytest.mark.negative
@pytest.mark.xfail(strict=True, reason="Defect: checkout date before checkin date is accepted")
def test_checkout_before_checkin(api, auth, payload):
    """TC-API-18 | Invalid date range
    Steps: POST /booking with checkout earlier than checkin
    Expected: 400 Bad Request
    """
    payload["bookingdates"] = {"checkin": "2027-01-15", "checkout": "2027-01-10"}
    assert create_and_cleanup(api, auth, payload).status_code == 400
