import re

import pytest
from playwright.sync_api import Page, expect

from data.users import INVALID_USER, LOCKED_OUT_USER, STANDARD_USER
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


@pytest.mark.regression
def test_standard_user_can_logout(
    page: Page,
    logged_in_page: Page,
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> None:
    """Verify an authenticated user can log out and loses access to inventory."""
    inventory_page.logout()

    expect(page).to_have_url(re.compile(r".*/$"))
    expect(login_page.login_button).to_be_visible()

    inventory_page.goto()
    expect(login_page.error_message).to_contain_text(
        "You can only access '/inventory.html' when you are logged in."
    )


@pytest.mark.regression
def test_locked_out_user_cannot_login(page: Page, login_page: LoginPage) -> None:
    """Verify locked_out_user receives the locked-account error message."""
    login_page.goto()
    login_page.login_as(LOCKED_OUT_USER)

    expect(page).to_have_url(re.compile(r".*/$"))
    expect(login_page.error_message).to_contain_text("Sorry, this user has been locked out.")


@pytest.mark.regression
@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        pytest.param(
            INVALID_USER.username,
            INVALID_USER.password,
            "Username and password do not match any user in this service",
            id="wrong-credentials",
        ),
        pytest.param(
            "",
            STANDARD_USER.password,
            "Username is required",
            id="missing-username",
        ),
        pytest.param(
            STANDARD_USER.username,
            "",
            "Password is required",
            id="missing-password",
        ),
    ],
)
def test_invalid_login_shows_expected_error(
    login_page: LoginPage,
    username: str,
    password: str,
    expected_error: str,
) -> None:
    """Verify login validation errors for invalid or missing credentials."""
    login_page.goto()
    login_page.login(username, password)

    expect(login_page.error_message).to_contain_text(expected_error)


@pytest.mark.regression
def test_unauthenticated_inventory_access_is_blocked(
    page: Page,
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> None:
    """Verify direct navigation to inventory without a session redirects to login."""
    inventory_page.goto()

    expect(page).to_have_url(re.compile(r".*/$"))
    expect(login_page.error_message).to_contain_text(
        "You can only access '/inventory.html' when you are logged in."
    )
