import re

import pytest
from playwright.sync_api import Page, expect

from data.checkout import DEFAULT_CHECKOUT_INFO, CheckoutInfo
from data.products import BACKPACK, BIKE_LIGHT, TAX_RATE
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


@pytest.mark.regression
def test_complete_multi_item_checkout(
    page: Page,
    logged_in_page: Page,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    """Verify full E2E checkout math, confirmation, and cart reset."""
    inventory_page.add_item_to_cart(BACKPACK.name)
    inventory_page.add_item_to_cart(BIKE_LIGHT.name)
    inventory_page.open_cart()

    expect(page).to_have_url(re.compile(r".*/cart\.html"))
    assert cart_page.get_item_names() == [BACKPACK.name, BIKE_LIGHT.name]

    cart_page.proceed_to_checkout()
    expect(page).to_have_url(re.compile(r".*/checkout-step-one\.html"))

    checkout_page.submit_information(DEFAULT_CHECKOUT_INFO)
    expect(page).to_have_url(re.compile(r".*/checkout-step-two\.html"))

    expected_subtotal = round(BACKPACK.price + BIKE_LIGHT.price, 2)
    expected_tax = round(expected_subtotal * TAX_RATE, 2)
    expected_total = round(expected_subtotal + expected_tax, 2)

    assert checkout_page.get_subtotal() == expected_subtotal
    assert checkout_page.get_tax() == expected_tax
    assert checkout_page.get_total() == expected_total

    checkout_page.finish_checkout()
    expect(page).to_have_url(re.compile(r".*/checkout-complete\.html"))
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
    assert checkout_page.get_cart_count() == 0


@pytest.mark.regression
@pytest.mark.parametrize(
    ("checkout_info", "expected_error"),
    [
        pytest.param(
            CheckoutInfo(first_name="", last_name="QA", postal_code="50450"),
            "Error: First Name is required",
            id="missing-first-name",
        ),
        pytest.param(
            CheckoutInfo(first_name="Mirza", last_name="", postal_code="50450"),
            "Error: Last Name is required",
            id="missing-last-name",
        ),
        pytest.param(
            CheckoutInfo(first_name="Mirza", last_name="QA", postal_code=""),
            "Error: Postal Code is required",
            id="missing-postal-code",
        ),
    ],
)
def test_checkout_form_validation_errors(
    logged_in_page: Page,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
    checkout_info: CheckoutInfo,
    expected_error: str,
) -> None:
    """Verify checkout step one validates required customer fields."""
    inventory_page.add_item_to_cart(BACKPACK.name)
    inventory_page.open_cart()
    cart_page.proceed_to_checkout()

    checkout_page.submit_information(checkout_info)
    expect(checkout_page.error_message).to_have_text(expected_error)


@pytest.mark.regression
def test_remove_item_from_cart_and_continue_shopping(
    page: Page,
    logged_in_page: Page,
    inventory_page: InventoryPage,
    cart_page: CartPage,
) -> None:
    """Verify removing an item in the cart updates state and continues shopping."""
    inventory_page.add_item_to_cart(BACKPACK.name)
    inventory_page.add_item_to_cart(BIKE_LIGHT.name)
    inventory_page.open_cart()

    cart_page.remove_item(BACKPACK.name)

    assert cart_page.get_item_names() == [BIKE_LIGHT.name]
    expect(cart_page.cart_badge).to_have_text("1")

    cart_page.continue_shopping()
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(inventory_page.item_action_button(BACKPACK.name)).to_have_text("Add to cart")


@pytest.mark.regression
def test_cancel_checkout_returns_to_cart_with_items_preserved(
    page: Page,
    logged_in_page: Page,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    """Verify cancelling checkout step one returns to cart without losing items."""
    inventory_page.add_item_to_cart(BACKPACK.name)
    inventory_page.open_cart()
    cart_page.proceed_to_checkout()

    checkout_page.cancel()

    expect(page).to_have_url(re.compile(r".*/cart\.html"))
    assert cart_page.get_item_names() == [BACKPACK.name]
