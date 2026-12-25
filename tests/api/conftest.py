"""API fixtures: a session with JSON headers, an auth token, and a booking that is deleted after the test."""

import time

import pytest
import requests

from config import API_ADMIN, API_BASE_URL
from tests.api.data import NEW_BOOKING


def _wait_until_awake(session, seconds=60):
    """The free practice server sleeps when nobody uses it. Wait for it once here; the tests themselves never retry,
    so a real error is not hidden."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        try:
            if session.get(f"{API_BASE_URL}/ping", timeout=15).status_code < 500:
                return
        except requests.RequestException:
            pass
        time.sleep(3)


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json", "Accept": "application/json"})
    _wait_until_awake(s)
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
