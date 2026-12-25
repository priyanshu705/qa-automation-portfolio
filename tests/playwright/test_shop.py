"""The shop flows again, written with Playwright instead of Selenium.

What is different from the Selenium tests in tests/ui:
- expect(...) waits by itself until the condition is true (or the timeout ends): no WebDriverWait, no time.sleep.
- Locators use the site's data-test attributes, which do not change when the page's text or layout changes.
"""

import re

import pytest
from playwright.sync_api import Page, expect

from config import PASSWORD, UI_BASE_URL, USERS


def login(page: Page, user: str = "standard") -> None:
    page.goto(UI_BASE_URL)
    page.locator('[data-test="username"]').fill(USERS[user])
    page.locator('[data-test="password"]').fill(PASSWORD)
    page.locator('[data-test="login-button"]').click()


@pytest.mark.pw
@pytest.mark.smoke
def test_buy_one_product_end_to_end(page: Page):
    login(page)
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")
    page.locator('[data-test="shopping-cart-link"]').click()
    page.locator('[data-test="checkout"]').click()
    page.locator('[data-test="firstName"]').fill("Test")
    page.locator('[data-test="lastName"]').fill("User")
    page.locator('[data-test="postalCode"]').fill("110001")
    page.locator('[data-test="continue"]').click()
    expect(page.locator('[data-test="subtotal-label"]')).to_have_text("Item total: $29.99")
    page.locator('[data-test="finish"]').click()
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")


@pytest.mark.pw
def test_cart_badge_follows_add_and_remove(page: Page):
    login(page)
    badge = page.locator('[data-test="shopping-cart-badge"]')
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    expect(badge).to_have_text("2")
    page.locator('[data-test="remove-sauce-labs-backpack"]').click()
    expect(badge).to_have_text("1")
    page.locator('[data-test="remove-sauce-labs-bike-light"]').click()
    expect(badge).to_have_count(0)  # an empty cart shows no badge at all


@pytest.mark.pw
def test_sort_by_price_low_to_high(page: Page):
    login(page)
    page.locator('[data-test="product-sort-container"]').select_option("lohi")
    prices = [float(p.removeprefix("$")) for p in page.locator('[data-test="inventory-item-price"]').all_inner_texts()]
    assert len(prices) == 6 and prices == sorted(prices)


@pytest.mark.pw
def test_locked_out_user_sees_an_error(page: Page):
    login(page, "locked")
    expect(page.locator('[data-test="error"]')).to_contain_text("Sorry, this user has been locked out.")
    expect(page).to_have_url(UI_BASE_URL + "/")
