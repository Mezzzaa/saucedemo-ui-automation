import pytest
from playwright.sync_api import expect

from data.checkout import DEFAULT_CHECKOUT_INFO
from data.products import BACKPACK
from data.users import PROBLEM_USER
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.known_bug
@pytest.mark.xfail(
    reason="Known defect on problem_user: all catalog cards render the same 404 dog image.",
    strict=True,
)
def test_problem_user_product_images_are_unique(
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> None:
    """Verify each product card renders a distinct product image."""
    login_page.goto()
    login_page.login_as(PROBLEM_USER)

    image_sources = inventory_page.get_item_image_sources()
    assert len(image_sources) == 6
    assert len(set(image_sources)) == 6


@pytest.mark.known_bug
@pytest.mark.xfail(
    reason="Known defect on problem_user: inventory price sorting does not reorder items.",
    strict=True,
)
def test_problem_user_sort_by_price_high_to_low(
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> None:
    """Verify sorting by high-to-low price orders products descending."""
    login_page.goto()
    login_page.login_as(PROBLEM_USER)

    inventory_page.sort_by("hilo")
    actual_prices = inventory_page.get_item_prices()
    assert actual_prices == sorted(actual_prices, reverse=True)


@pytest.mark.known_bug
@pytest.mark.xfail(
    reason="Known defect on problem_user: last name input overwrites first name instead.",
    strict=True,
)
def test_problem_user_checkout_last_name_persists(
    login_page: LoginPage,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    """Verify checkout form retains both first name and last name inputs."""
    login_page.goto()
    login_page.login_as(PROBLEM_USER)

    inventory_page.add_item_to_cart(BACKPACK.name)
    inventory_page.open_cart()
    cart_page.proceed_to_checkout()

    checkout_page.fill_information(DEFAULT_CHECKOUT_INFO)

    expect(checkout_page.first_name_input).to_have_value(DEFAULT_CHECKOUT_INFO.first_name)
    expect(checkout_page.last_name_input).to_have_value(DEFAULT_CHECKOUT_INFO.last_name)
