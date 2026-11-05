"""Checkout: the full purchase (end-to-end) and the form validation."""

import pytest

from config import PASSWORD, USERS
from pages.checkout_page import CartPage, CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def _to_checkout(driver, user="standard", products=("Sauce Labs Backpack",)):
    LoginPage(driver).open().login(USERS[user], PASSWORD)
    inventory = InventoryPage(driver)
    for p in products:
        inventory.add_to_cart(p)
    inventory.open_cart()
    CartPage(driver).checkout()
    return CheckoutPage(driver)


@pytest.mark.ui
@pytest.mark.smoke
def test_end_to_end_purchase(driver):
    checkout = _to_checkout(driver, products=("Sauce Labs Backpack", "Sauce Labs Bike Light"))
    checkout.fill_details("Asha", "Verma", "201310")
    assert checkout.subtotal() == pytest.approx(29.99 + 9.99)
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"


@pytest.mark.ui
@pytest.mark.parametrize("first, last, postal, error", [
    ("", "Verma", "201310", "Error: First Name is required"),
    ("Asha", "", "201310", "Error: Last Name is required"),
    ("Asha", "Verma", "", "Error: Postal Code is required"),
])
def test_checkout_form_requires_every_field(driver, first, last, postal, error):
    checkout = _to_checkout(driver)
    checkout.fill_details(first, last, postal)
    assert checkout.error_message() == error
