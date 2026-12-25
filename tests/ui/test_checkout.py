"""Checkout: the full purchase (end-to-end) and the form validation."""

import pytest

from config import PASSWORD, USERS
from pages.checkout_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_end_to_end_purchase(to_checkout):
    checkout = to_checkout(products=("Sauce Labs Backpack", "Sauce Labs Bike Light"))
    checkout.fill_details("Asha", "Verma", "201310")
    assert checkout.subtotal() == pytest.approx(29.99 + 9.99)
    assert checkout.tax() > 0
    assert checkout.total() == pytest.approx(checkout.subtotal() + checkout.tax())
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"


@pytest.mark.ui
def test_remove_item_on_the_cart_page(driver):
    LoginPage(driver).open().login(USERS["standard"], PASSWORD)
    inventory = InventoryPage(driver)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.names() == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    cart.remove("Sauce Labs Backpack")
    assert cart.names() == ["Sauce Labs Bike Light"]


@pytest.mark.ui
@pytest.mark.parametrize("first, last, postal, error", [
    ("", "Verma", "201310", "Error: First Name is required"),
    ("Asha", "", "201310", "Error: Last Name is required"),
    ("Asha", "Verma", "", "Error: Postal Code is required"),
])
def test_checkout_form_requires_every_field(to_checkout, first, last, postal, error):
    checkout = to_checkout()
    checkout.fill_details(first, last, postal)
    assert checkout.error_message() == error
