"""Test settings in one place. Both sites are public practice apps made for test automation.

Set the environment variables UI_BASE_URL / API_BASE_URL to run the same tests on another copy of the apps."""

import os

UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com").rstrip("/")
API_BASE_URL = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com").rstrip("/")

PASSWORD = "secret_sauce"  # public demo password shown on the saucedemo login page
USERS = {
    "standard": "standard_user",
    "locked": "locked_out_user",
    "problem": "problem_user",  # has deliberate bugs; see docs/bug-reports.md
}

API_ADMIN = {"username": "admin", "password": "password123"}  # public demo credentials from the API docs

TIMEOUT = 10  # seconds to wait for an element before failing
