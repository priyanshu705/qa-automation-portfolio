"""API fixtures: a session with JSON headers, an auth token, and a booking that is deleted after the test."""

import pytest
import requests

from config import API_ADMIN, API_BASE_URL

NEW_BOOKING = {
    "firstname": "Asha", "lastname": "Verma", "totalprice": 4500, "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"}, "additionalneeds": "Breakfast",
}


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    yield s
    s.close()


@pytest.fixture(scope="session")
def token(api):
    r = api.post(f"{API_BASE_URL}/auth", json=API_ADMIN, timeout=30)
    assert r.status_code == 200
    return r.json()["token"]


@pytest.fixture
def booking(api, token):
    r = api.post(f"{API_BASE_URL}/booking", json=NEW_BOOKING, timeout=30)
    assert r.status_code == 200
    booking_id = r.json()["bookingid"]
    yield booking_id
    api.delete(f"{API_BASE_URL}/booking/{booking_id}", cookies={"token": token}, timeout=30)  # clean up
