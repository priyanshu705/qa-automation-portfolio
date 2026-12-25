"""UI fixture: the shared way to the checkout form."""

import pytest

from config import PASSWORD, USERS
from pages.checkout_page import CartPage, CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def to_checkout(driver):
    """Call it to log in, put the products in the cart and open the checkout form."""
    def go(user="standard", products=("Sauce Labs Backpack",)):
        LoginPage(driver).open().login(USERS[user], PASSWORD)
        inventory = InventoryPage(driver)
        for product in products:
            inventory.add_to_cart(product)
        inventory.open_cart()
        CartPage(driver).checkout()
        return CheckoutPage(driver)
    return go
