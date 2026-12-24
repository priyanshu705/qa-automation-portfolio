"""Login: data-driven. Every row in data/login_cases.json becomes its own test case."""

import json
from pathlib import Path

import pytest

from config import PASSWORD, UI_BASE_URL, USERS
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

CASES = json.loads((Path(__file__).parents[2] / "data" / "login_cases.json").read_text(encoding="utf-8"))


@pytest.mark.ui
@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_login(driver, case):
    page = LoginPage(driver).open()
    page.login(case["username"], case["password"])
    if case["error"] is None:
        assert InventoryPage(driver).is_loaded()
    else:
        assert page.error_message() == case["error"]


@pytest.mark.ui
@pytest.mark.smoke
def test_logged_out_user_cannot_open_inventory(driver):
    """Security check: typing the inventory URL without logging in must send you back to login."""
    driver.get(f"{UI_BASE_URL}/inventory.html")
    assert "You can only access '/inventory.html' when you are logged in" in LoginPage(driver).error_message()


@pytest.mark.ui
def test_logout_ends_the_session(driver):
    """After logout the products page must be closed again, not only hidden behind the login form."""
    LoginPage(driver).open().login(USERS["standard"], PASSWORD)
    InventoryPage(driver).logout()
    assert LoginPage(driver).is_loaded()
    driver.get(f"{UI_BASE_URL}/inventory.html")
    assert "You can only access '/inventory.html' when you are logged in" in LoginPage(driver).error_message()
