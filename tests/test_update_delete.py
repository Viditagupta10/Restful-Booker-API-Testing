import pytest


@pytest.mark.smoke
def test_full_update(api, auth, booking):
    """TC-API-11 | Full update (PUT)
    Steps: PUT /booking/{id} with new data and token
    Expected: 200 and a following GET returns the new data
    """
    booking_id, payload = booking
    payload.update(firstname="Updated", totalprice=300)
    response = api.request("PUT", f"/booking/{booking_id}", json=payload, headers=auth)
    assert response.status_code == 200
    assert api.request("GET", f"/booking/{booking_id}").json() == payload


@pytest.mark.regression
def test_partial_update(api, auth, booking):
    """TC-API-12 | Partial update (PATCH)
    Steps: PATCH only firstname
    Expected: firstname changes, other fields stay the same
    """
    booking_id, payload = booking
    response = api.request("PATCH", f"/booking/{booking_id}",
                           json={"firstname": "Patched"}, headers=auth)
    assert response.status_code == 200
    assert response.json() == {**payload, "firstname": "Patched"}


@pytest.mark.negative
@pytest.mark.parametrize("method", ["PUT", "PATCH", "DELETE"])
@pytest.mark.parametrize("headers", [{}, {"Cookie": "token=invalid"}], ids=["no-token", "bad-token"])
def test_write_needs_auth(api, booking, method, headers):
    """TC-API-13 | Authorization on write operations
    Steps: Call PUT, PATCH, DELETE without a valid token
    Expected: 403 and booking is unchanged
    """
    booking_id, payload = booking
    response = api.request(method, f"/booking/{booking_id}", json=payload, headers=headers)
    assert response.status_code == 403
    assert api.request("GET", f"/booking/{booking_id}").json() == payload


@pytest.mark.smoke
def test_delete_removes_booking(api, auth, booking):
    """TC-API-14 | Delete booking
    Steps: DELETE /booking/{id}, then GET the same id
    Expected: Delete succeeds and GET returns 404
    """
    booking_id = booking[0]
    assert api.request("DELETE", f"/booking/{booking_id}", headers=auth).ok
    assert api.request("GET", f"/booking/{booking_id}").status_code == 404


@pytest.mark.negative
@pytest.mark.xfail(strict=True, reason="Defect: successful DELETE returns 201 Created instead of 200/204")
def test_delete_status(api, auth, booking):
    """TC-API-15 | Status code for delete
    Steps: DELETE /booking/{id}
    Expected: 200 or 204
    """
    response = api.request("DELETE", f"/booking/{booking[0]}", headers=auth)
    assert response.status_code in (200, 204)
