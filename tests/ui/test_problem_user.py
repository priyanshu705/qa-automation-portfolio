"""saucedemo's `problem_user` has bugs built in on purpose. These tests find them; each is written up in
docs/bug-reports.md. They are marked xfail(strict=True): the run stays green while the bug exists, and turns
red the day the bug is fixed (so the bug report can be closed)."""

import pytest

from config import PASSWORD, USERS
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from tests.ui.test_checkout import _to_checkout


@pytest.fixture
def problem_inventory(driver):
    LoginPage(driver).open().login(USERS["problem"], PASSWORD)
    return InventoryPage(driver)


@pytest.mark.ui
@pytest.mark.known_bug
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="BUG-001: every product shows the same image for problem_user")
def test_bug001_product_images(problem_inventory):
    assert len(set(problem_inventory.image_sources())) == 6


@pytest.mark.ui
@pytest.mark.known_bug
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="BUG-002: sorting Z to A does nothing for problem_user")
def test_bug002_sort_z_to_a(problem_inventory):
    problem_inventory.sort_by("za")
    names = problem_inventory.names()
    assert names == sorted(names, reverse=True)


@pytest.mark.ui
@pytest.mark.known_bug
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="BUG-003: typing in Last Name changes First Name for problem_user")
def test_bug003_last_name_field(driver):
    checkout = _to_checkout(driver, user="problem")
    checkout.type(CheckoutPage.FIRST_NAME, "Asha")
    checkout.type(CheckoutPage.LAST_NAME, "Verma")
    assert checkout.field_value(CheckoutPage.LAST_NAME) == "Verma"
