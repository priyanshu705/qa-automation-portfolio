"""Test settings in one place. Both sites are public practice apps made for test automation."""

UI_BASE_URL = "https://www.saucedemo.com"
API_BASE_URL = "https://restful-booker.herokuapp.com"

PASSWORD = "secret_sauce"  # public demo password shown on the saucedemo login page
USERS = {
    "standard": "standard_user",
    "locked": "locked_out_user",
    "problem": "problem_user",  # has deliberate bugs; see docs/bug-reports.md
}

API_ADMIN = {"username": "admin", "password": "password123"}  # public demo credentials from the API docs

TIMEOUT = 10  # seconds to wait for an element before failing
