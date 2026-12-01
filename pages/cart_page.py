from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object for the SauceDemo shopping cart page."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_items = page.get_by_test_id("inventory-item")
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.continue_shopping_button = page.get_by_test_id("continue-shopping")
        self.checkout_button = page.get_by_test_id("checkout")

    def goto(self) -> None:
        """Navigate directly to the cart page."""
        self.open("/cart.html")

    def get_item_names(self) -> list[str]:
        """Return product names currently in the cart."""
        return [text.strip() for text in self.item_names.all_inner_texts()]

    def remove_item(self, product_name: str) -> None:
        """Remove a product from the cart by its exact name."""
        self.item_card(product_name).get_by_role("button", name="Remove").click()

    def continue_shopping(self) -> None:
        """Return from the cart to the inventory page."""
        self.continue_shopping_button.click()

    def proceed_to_checkout(self) -> None:
        """Proceed from the cart to Checkout Step One."""
        self.checkout_button.click()
