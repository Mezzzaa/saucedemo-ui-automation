import re

import pytest
from playwright.sync_api import Page, expect

from data.products import BACKPACK, BIKE_LIGHT, BOLT_TSHIRT
from pages.inventory_page import InventoryPage


@pytest.mark.regression
@pytest.mark.parametrize(
    ("sort_option", "sort_by_price", "reverse"),
    [
        pytest.param("az", False, False, id="name-a-to-z"),
        pytest.param("za", False, True, id="name-z-to-a"),
        pytest.param("lohi", True, False, id="price-low-to-high"),
        pytest.param("hilo", True, True, id="price-high-to-low"),
    ],
)
def test_sort_products(
    logged_in_page: Page,
    inventory_page: InventoryPage,
    sort_option: str,
    sort_by_price: bool,
    reverse: bool,
) -> None:
    """Verify all inventory sort options order products accurately."""
    inventory_page.sort_by(sort_option)

    if sort_by_price:
        actual_prices = inventory_page.get_item_prices()
        assert actual_prices == sorted(actual_prices, reverse=reverse)
    else:
        actual_names = inventory_page.get_item_names()
        assert actual_names == sorted(actual_names, reverse=reverse)


@pytest.mark.regression
def test_add_and_remove_items_updates_cart_badge(
    logged_in_page: Page,
    inventory_page: InventoryPage,
) -> None:
    """Verify adding and removing products updates action buttons and cart badge."""
    assert inventory_page.get_cart_count() == 0

    inventory_page.add_item_to_cart(BACKPACK.name)
    inventory_page.add_item_to_cart(BIKE_LIGHT.name)

    expect(inventory_page.cart_badge).to_have_text("2")
    expect(inventory_page.item_action_button(BACKPACK.name)).to_have_text("Remove")
    expect(inventory_page.item_action_button(BIKE_LIGHT.name)).to_have_text("Remove")

    inventory_page.remove_item_from_cart(BIKE_LIGHT.name)

    expect(inventory_page.cart_badge).to_have_text("1")
    expect(inventory_page.item_action_button(BIKE_LIGHT.name)).to_have_text("Add to cart")


@pytest.mark.regression
def test_item_details_syncs_cart_state_with_inventory(
    page: Page,
    logged_in_page: Page,
    inventory_page: InventoryPage,
) -> None:
    """Verify adding an item from its detail page updates the inventory state."""
    inventory_page.open_item_details(BOLT_TSHIRT.name)

    expect(page).to_have_url(re.compile(r".*/inventory-item\.html\?id=\d+"))
    expect(inventory_page.detail_name).to_have_text(BOLT_TSHIRT.name)
    expect(inventory_page.detail_price).to_have_text(f"${BOLT_TSHIRT.price:.2f}")

    inventory_page.add_detail_item_to_cart()
    expect(inventory_page.detail_remove_button).to_be_visible()
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.back_to_products()
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(inventory_page.item_action_button(BOLT_TSHIRT.name)).to_have_text("Remove")
