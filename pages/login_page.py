from playwright.sync_api import Page

from data.users import UserCredentials
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for the SauceDemo login screen."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input = page.get_by_test_id("username")
        self.password_input = page.get_by_test_id("password")
        self.login_button = page.get_by_test_id("login-button")
        self.error_message = page.get_by_test_id("error")

    def goto(self) -> None:
        """Navigate to the login page."""
        self.open("/")

    def login(self, username: str, password: str) -> None:
        """Fill credentials and submit the login form."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def login_as(self, user: UserCredentials) -> None:
        """Log in using a UserCredentials object."""
        self.login(user.username, user.password)
