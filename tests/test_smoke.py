import re

import pytest
from playwright.sync_api import Page, expect

from data.users import STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_page_loads(page: Page, login_page: LoginPage) -> None:
    """Verify the SauceDemo login page loads and displays core login controls."""
    login_page.goto()

    expect(page).to_have_title("Swag Labs")
    expect(login_page.username_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_enabled()


@pytest.mark.smoke
def test_standard_user_can_login(
    page: Page,
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> None:
    """Verify standard_user can sign in and reach the product inventory."""
    login_page.goto()
    login_page.login_as(STANDARD_USER)

    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(inventory_page.page_title).to_have_text("Products")
    expect(inventory_page.inventory_items).to_have_count(6)
