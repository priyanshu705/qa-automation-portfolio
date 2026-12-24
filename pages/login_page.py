from selenium.webdriver.common.by import By

from config import UI_BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get(UI_BASE_URL)
        return self

    def is_loaded(self) -> bool:
        return self.find(self.LOGIN_BUTTON).is_displayed()

    def login(self, username: str, password: str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def error_message(self) -> str:
        return self.text_of(self.ERROR)
