from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT = (By.ID, "checkout")

    def names(self) -> list[str]:
        self.find(self.CHECKOUT)  # only on the cart page: the products page uses the same item locator
        return [e.text for e in self.find_all(self.ITEM_NAMES)]

    def remove(self, product_name: str):
        slug = product_name.lower().replace(" ", "-")
        self.click((By.CSS_SELECTOR, f"[data-test='remove-{slug}']"))

    def checkout(self):
        self.click(self.CHECKOUT)


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def fill_details(self, first: str, last: str, postal: str):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE)

    def field_value(self, locator) -> str:
        return self.find(locator).get_attribute("value")

    def _amount(self, locator) -> float:
        return float(self.text_of(locator).split("$")[1])  # "Item total: $29.99" -> 29.99

    def subtotal(self) -> float:
        return self._amount(self.SUBTOTAL)

    def tax(self) -> float:
        return self._amount(self.TAX)

    def total(self) -> float:
        return self._amount(self.TOTAL)

    def finish(self):
        self.click(self.FINISH)

    def confirmation(self) -> str:
        return self.text_of(self.COMPLETE_HEADER)

    def error_message(self) -> str:
        return self.text_of(self.ERROR)
