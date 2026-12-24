"""restful-booker API: CRUD, authentication and negative cases."""

import pytest
import requests
from jsonschema import validate

from config import API_BASE_URL
from tests.api.conftest import NEW_BOOKING

pytestmark = pytest.mark.api

# The "contract": which fields a booking must have, and their types.
BOOKING_SCHEMA = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "number"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
            "properties": {
                "checkin": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
                "checkout": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
            },
        },
        "additionalneeds": {"type": "string"},
    },
}


@pytest.mark.smoke
def test_health_check(api):
    assert api.get(f"{API_BASE_URL}/ping", timeout=30).status_code == 201


def test_create_booking_returns_what_was_sent(api, token):
    r = api.post(f"{API_BASE_URL}/booking", json=NEW_BOOKING, timeout=30)
    assert r.status_code == 200
    body = r.json()
    # Clean up before the checks, so a failed check does not leave test data on the shared site.
    api.delete(f"{API_BASE_URL}/booking/{body['bookingid']}", cookies={"token": token}, timeout=30)
    assert isinstance(body["bookingid"], int) and body["booking"] == NEW_BOOKING


def test_get_booking(api, booking):
    r = api.get(f"{API_BASE_URL}/booking/{booking}", timeout=30)
    assert r.status_code == 200 and r.json()["firstname"] == "Asha"
    assert r.elapsed.total_seconds() < 5  # simple response-time check


def test_booking_matches_the_schema(api, booking):
    validate(api.get(f"{API_BASE_URL}/booking/{booking}", timeout=30).json(), BOOKING_SCHEMA)


def test_filter_by_name_finds_the_booking(api, booking):
    name = {"firstname": NEW_BOOKING["firstname"], "lastname": NEW_BOOKING["lastname"]}
    r = api.get(f"{API_BASE_URL}/booking", params=name, timeout=30)
    assert r.status_code == 200
    assert booking in [b["bookingid"] for b in r.json()]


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


def test_unsupported_accept_header_is_rejected(booking):
    """The API cannot answer in HTML, so 'Accept: text/html' returns 418. Uses its own booking: a fixed id such as
    /booking/1 can be deleted by anyone on this shared site, and then the answer is 404 instead."""
    r = requests.get(f"{API_BASE_URL}/booking/{booking}", headers={"Accept": "text/html"}, timeout=30)
    assert r.status_code == 418


# ---- known bugs, see docs/bug-reports.md ----

@pytest.mark.known_bug
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="BUG-004: a missing field gives 500 instead of 400")
@pytest.mark.parametrize("field", ["firstname", "totalprice", "bookingdates"])
def test_bug004_missing_field_is_a_client_error(api, field):
    incomplete = {k: v for k, v in NEW_BOOKING.items() if k != field}
    assert api.post(f"{API_BASE_URL}/booking", json=incomplete, timeout=30).status_code == 400


@pytest.mark.known_bug
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="BUG-005: deleting an unknown id gives 405 instead of 404")
def test_bug005_delete_unknown_booking(api, token):
    r = api.delete(f"{API_BASE_URL}/booking/999999999", cookies={"token": token}, timeout=30)
    assert r.status_code == 404
