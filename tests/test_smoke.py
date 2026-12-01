import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_login_page_loads(page: Page) -> None:
    """Verify the SauceDemo login page loads and displays core login controls."""
    page.goto("/")

    expect(page).to_have_title("Swag Labs")
    expect(page.locator('[data-test="username"]')).to_be_visible()
    expect(page.locator('[data-test="password"]')).to_be_visible()
    expect(page.locator('[data-test="login-button"]')).to_be_enabled()
