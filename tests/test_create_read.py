import pytest


@pytest.mark.smoke
def test_create_booking(api, auth, payload):
    """TC-API-05 | Create booking
    Steps: POST /booking with a valid body
    Expected: 200, numeric bookingid, response data equals request data
    """
    response = api.request("POST", "/booking", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["bookingid"], int)
    assert data["booking"] == payload
    api.request("DELETE", f"/booking/{data['bookingid']}", headers=auth)


@pytest.mark.smoke
def test_get_booking(api, booking):
    """TC-API-06 | Read booking by id
    Steps: Create a booking, GET /booking/{id}
    Expected: 200 and saved data matches
    """
    booking_id, payload = booking
    response = api.request("GET", f"/booking/{booking_id}")
    assert response.status_code == 200
    assert response.json() == payload


@pytest.mark.regression
def test_response_schema(api, booking):
    """TC-API-07 | Response field types
    Steps: GET /booking/{id}
    Expected: All fields have the documented data types
    """
    data = api.request("GET", f"/booking/{booking[0]}").json()
    types = {"firstname": str, "lastname": str, "totalprice": int,
             "depositpaid": bool, "bookingdates": dict, "additionalneeds": str}
    for field, expected in types.items():
        assert isinstance(data[field], expected), field


@pytest.mark.regression
def test_list_contains_new_booking(api, booking):
    """TC-API-08 | List bookings
    Steps: Create a booking, GET /booking
    Expected: New id is in the list
    """
    ids = [item["bookingid"] for item in api.request("GET", "/booking").json()]
    assert booking[0] in ids


@pytest.mark.regression
def test_filter_by_name(api, booking):
    """TC-API-09 | Filter by name
    Steps: GET /booking?firstname=&lastname=
    Expected: Result includes the new booking
    """
    booking_id, payload = booking
    params = {k: payload[k] for k in ("firstname", "lastname")}
    result = api.request("GET", "/booking", params=params).json()
    assert booking_id in [item["bookingid"] for item in result]


@pytest.mark.negative
@pytest.mark.parametrize("bad_id", ["99999999", "abc"])
def test_unknown_booking(api, bad_id):
    """TC-API-10 | Unknown booking id
    Steps: GET /booking/{invalid id}
    Expected: 404
    """
    assert api.request("GET", f"/booking/{bad_id}").status_code == 404
