from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_IMAGES = (By.CSS_SELECTOR, ".inventory_item_img img")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def is_loaded(self) -> bool:
        return self.text_of(self.TITLE) == "Products"

    def names(self) -> list[str]:
        return [e.text for e in self.find_all(self.ITEM_NAMES)]

    def prices(self) -> list[float]:
        return [float(e.text.replace("$", "")) for e in self.find_all(self.ITEM_PRICES)]

    def image_sources(self) -> list[str]:
        return [e.get_attribute("src") for e in self.find_all(self.ITEM_IMAGES)]

    def sort_by(self, value: str):
        """value: az, za, lohi (price low to high) or hilo."""
        Select(self.find(self.SORT)).select_by_value(value)

    def add_to_cart(self, product_name: str):
        slug = product_name.lower().replace(" ", "-")
        self.click((By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']"))

    def remove_from_cart(self, product_name: str):
        slug = product_name.lower().replace(" ", "-")
        self.click((By.CSS_SELECTOR, f"[data-test='remove-{slug}']"))

    def cart_count(self) -> int:
        return int(self.text_of(self.CART_BADGE)) if self.is_visible(self.CART_BADGE) else 0

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU)
        self.click(self.LOGOUT)  # waits until the menu has slid in and the link can be clicked
