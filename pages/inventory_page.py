import re

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object for the SauceDemo product catalog and item detail views."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.sort_select = page.get_by_test_id("product-sort-container")
        self.inventory_items = page.get_by_test_id("inventory-item")
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.item_images = self.inventory_items.locator("img")
        self.detail_name = page.locator(".inventory_details_name")
        self.detail_price = page.locator(".inventory_details_price")
        self.detail_add_to_cart_button = page.get_by_test_id("add-to-cart")
        self.detail_remove_button = page.get_by_test_id("remove")
        self.back_to_products_button = page.get_by_test_id("back-to-products")

    def goto(self) -> None:
        """Navigate directly to the inventory page."""
        self.open("/inventory.html")

    def sort_by(self, option_value: str) -> None:
        """Select a sort option by value ('az', 'za', 'lohi', 'hilo')."""
        self.sort_select.select_option(option_value)

    def get_item_names(self) -> list[str]:
        """Return visible product names in display order."""
        return [text.strip() for text in self.item_names.all_inner_texts()]

    def get_item_prices(self) -> list[float]:
        """Return visible product prices as floats in display order."""
        return [self.parse_amount(text) for text in self.item_prices.all_inner_texts()]

    def get_item_image_sources(self) -> list[str]:
        """Return image src attributes for all displayed products."""
        return [
            self.item_images.nth(index).get_attribute("src") or ""
            for index in range(self.item_images.count())
        ]

    def item_action_button(self, product_name: str) -> Locator:
        """Return the Add to cart / Remove button inside a product card."""
        return self.item_card(product_name).get_by_role(
            "button",
            name=re.compile(r"^(Add to cart|Remove)$"),
        )

    def add_item_to_cart(self, product_name: str) -> None:
        """Add a specific product to the cart from the inventory list."""
        self.item_card(product_name).get_by_role("button", name="Add to cart").click()

    def remove_item_from_cart(self, product_name: str) -> None:
        """Remove a specific product from the cart on the inventory list."""
        self.item_card(product_name).get_by_role("button", name="Remove").click()

    def open_item_details(self, product_name: str) -> None:
        """Click a product title to open its detail page."""
        self.item_card(product_name).get_by_test_id("inventory-item-name").click()

    def add_detail_item_to_cart(self) -> None:
        """Click Add to cart on the product detail page."""
        self.detail_add_to_cart_button.click()

    def back_to_products(self) -> None:
        """Return from the product detail page to the inventory list."""
        self.back_to_products_button.click()
