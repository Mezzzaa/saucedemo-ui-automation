from playwright.sync_api import Page

from data.checkout import CheckoutInfo
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object covering SauceDemo checkout information, overview, and completion."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Step One: Customer information
        self.first_name_input = page.get_by_test_id("firstName")
        self.last_name_input = page.get_by_test_id("lastName")
        self.postal_code_input = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.cancel_button = page.get_by_test_id("cancel")
        self.error_message = page.get_by_test_id("error")

        # Step Two: Overview & totals
        self.subtotal_label = page.get_by_test_id("subtotal-label")
        self.tax_label = page.get_by_test_id("tax-label")
        self.total_label = page.get_by_test_id("total-label")
        self.finish_button = page.get_by_test_id("finish")

        # Complete
        self.complete_header = page.get_by_test_id("complete-header")
        self.complete_text = page.get_by_test_id("complete-text")
        self.back_home_button = page.get_by_test_id("back-to-products")

    def fill_information(self, info: CheckoutInfo) -> None:
        """Fill checkout customer information fields."""
        self.first_name_input.fill(info.first_name)
        self.last_name_input.fill(info.last_name)
        self.postal_code_input.fill(info.postal_code)

    def submit_information(self, info: CheckoutInfo) -> None:
        """Fill customer information and click Continue."""
        self.fill_information(info)
        self.continue_button.click()

    def cancel(self) -> None:
        """Click Cancel on the current checkout step."""
        self.cancel_button.click()

    def get_subtotal(self) -> float:
        """Parse the item subtotal amount on Checkout Overview."""
        return self.parse_amount(self.subtotal_label.inner_text())

    def get_tax(self) -> float:
        """Parse the tax amount on Checkout Overview."""
        return self.parse_amount(self.tax_label.inner_text())

    def get_total(self) -> float:
        """Parse the grand total amount on Checkout Overview."""
        return self.parse_amount(self.total_label.inner_text())

    def finish_checkout(self) -> None:
        """Click Finish to complete the order."""
        self.finish_button.click()

    def back_home(self) -> None:
        """Click Back Home after order completion."""
        self.back_home_button.click()
