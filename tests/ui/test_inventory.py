"""Products page: sorting and the cart badge."""

import pytest

from config import PASSWORD, USERS
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def inventory(driver):
    LoginPage(driver).open().login(USERS["standard"], PASSWORD)
    return InventoryPage(driver)


@pytest.mark.ui
@pytest.mark.parametrize("order, key, reverse", [
    ("az", "names", False), ("za", "names", True), ("lohi", "prices", False), ("hilo", "prices", True)])
def test_sorting(inventory, order, key, reverse):
    inventory.sort_by(order)
    values = getattr(inventory, key)()
    assert values == sorted(values, reverse=reverse)


@pytest.mark.ui
@pytest.mark.smoke
def test_add_and_remove_updates_cart_badge(inventory):
    assert inventory.cart_count() == 0
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    assert inventory.cart_count() == 2
    inventory.remove_from_cart("Sauce Labs Backpack")
    assert inventory.cart_count() == 1


@pytest.mark.ui
def test_every_product_has_its_own_image(inventory):
    sources = inventory.image_sources()
    assert len(sources) == 6 and len(set(sources)) == 6
