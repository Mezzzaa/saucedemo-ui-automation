import re

from playwright.sync_api import Locator, Page


class BasePage:
    """Base Page Object providing shared header navigation and element helpers."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.page_title = page.get_by_test_id("title")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")
        self.reset_app_state_link = page.get_by_test_id("reset-sidebar-link")
        self.close_menu_button = page.get_by_role("button", name="Close Menu")

    def open(self, path: str = "/") -> None:
        """Navigate to a path relative to the configured base URL."""
        self.page.goto(path)

    def open_cart(self) -> None:
        """Click the header shopping cart icon."""
        self.cart_link.click()

    def open_menu(self) -> None:
        """Open the left navigation drawer."""
        self.menu_button.click()

    def logout(self) -> None:
        """Log out via the sidebar menu."""
        self.open_menu()
        self.logout_link.click()

    def reset_app_state(self) -> None:
        """Reset cart/app state via the sidebar menu and close the drawer."""
        self.open_menu()
        self.reset_app_state_link.click()
        self.close_menu_button.click()

    def get_cart_count(self) -> int:
        """Return the numeric badge count on the cart icon, or 0 when absent."""
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text().strip())

    def item_card(self, product_name: str) -> Locator:
        """Return the product card container matching the exact product name."""
        name_locator = self.page.get_by_test_id("inventory-item-name").filter(
            has_text=re.compile(rf"^{re.escape(product_name)}$")
        )
        return self.page.get_by_test_id("inventory-item").filter(has=name_locator)

    @staticmethod
    def parse_amount(text: str) -> float:
        """Extract a dollar amount from labels such as '$29.99' or 'Tax: $3.20'."""
        match = re.search(r"\$([0-9]+(?:\.[0-9]{2})?)", text)
        if not match:
            raise ValueError(f"Could not parse currency amount from: {text!r}")
        return float(match.group(1))
