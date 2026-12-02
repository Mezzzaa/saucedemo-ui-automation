import os
import re

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page, Playwright, expect

from data.users import STANDARD_USER
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

load_dotenv()


@pytest.fixture(scope="session", autouse=True)
def configure_test_id_attribute(playwright: Playwright) -> None:
    """Configure Playwright's get_by_test_id() to match SauceDemo's data-test attribute."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    """Resolve base URL with precedence: CLI --base-url > BASE_URL env > pyproject.toml."""
    return (
        pytestconfig.getoption("--base-url")
        or os.getenv("BASE_URL")
        or pytestconfig.getini("base_url")
        or "https://www.saucedemo.com"
    )


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Provide LoginPage Page Object."""
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    """Provide InventoryPage Page Object."""
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    """Provide CartPage Page Object."""
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    """Provide CheckoutPage Page Object."""
    return CheckoutPage(page)


@pytest.fixture
def logged_in_page(page: Page, login_page: LoginPage) -> Page:
    """Authenticate as standard_user and return the logged-in page."""
    login_page.goto()
    login_page.login_as(STANDARD_USER)
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    return page
