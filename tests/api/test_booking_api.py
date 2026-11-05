"""restful-booker API: CRUD, authentication and negative cases."""

import pytest
import requests

from config import API_BASE_URL
from tests.api.conftest import NEW_BOOKING

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_health_check(api):
    assert api.get(f"{API_BASE_URL}/ping", timeout=30).status_code == 201


def test_create_booking_returns_what_was_sent(api):
    r = api.post(f"{API_BASE_URL}/booking", json=NEW_BOOKING, timeout=30)
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body["bookingid"], int) and body["booking"] == NEW_BOOKING


def test_get_booking(api, booking):
    r = api.get(f"{API_BASE_URL}/booking/{booking}", timeout=30)
    assert r.status_code == 200 and r.json()["firstname"] == "Asha"
    assert r.elapsed.total_seconds() < 5  # simple response-time check


def test_full_update_with_token(api, booking, token):
    changed = {**NEW_BOOKING, "totalprice": 5000, "additionalneeds": "Dinner"}
    r = api.put(f"{API_BASE_URL}/booking/{booking}", json=changed, cookies={"token": token}, timeout=30)
    assert r.status_code == 200 and r.json()["totalprice"] == 5000


def test_partial_update_with_token(api, booking, token):
    r = api.patch(f"{API_BASE_URL}/booking/{booking}", json={"firstname": "Ravi"}, cookies={"token": token}, timeout=30)
    assert r.status_code == 200 and r.json()["firstname"] == "Ravi" and r.json()["lastname"] == "Verma"


def test_delete_then_get_returns_404(api, token):
    booking_id = api.post(f"{API_BASE_URL}/booking", json=NEW_BOOKING, timeout=30).json()["bookingid"]
    assert api.delete(f"{API_BASE_URL}/booking/{booking_id}", cookies={"token": token}, timeout=30).status_code == 201
    assert api.get(f"{API_BASE_URL}/booking/{booking_id}", timeout=30).status_code == 404


# ---- negative tests ----

def test_update_without_token_is_forbidden(api, booking):
    r = api.put(f"{API_BASE_URL}/booking/{booking}", json=NEW_BOOKING, timeout=30)
    assert r.status_code == 403


def test_auth_with_wrong_password_gives_no_token(api):
    r = api.post(f"{API_BASE_URL}/auth", json={"username": "admin", "password": "wrong"}, timeout=30)
    assert r.status_code == 200 and r.json() == {"reason": "Bad credentials"}


def test_unknown_booking_returns_404(api):
    assert api.get(f"{API_BASE_URL}/booking/999999999", timeout=30).status_code == 404


def test_missing_accept_header_is_rejected():
    """The API only answers JSON clients: without 'Accept: application/json' it returns 418."""
    r = requests.get(f"{API_BASE_URL}/booking/1", headers={"Accept": "text/html"}, timeout=30)
    assert r.status_code == 418
