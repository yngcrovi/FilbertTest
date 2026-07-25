"""Products page object — inventory listing."""

from typing import Optional

from playwright.sync_api import Page

from saucedemo_tests.components.header import Header
from saucedemo_tests.components.product_card import ProductCard
from saucedemo_tests.models.product import Product
from saucedemo_tests.pages.base_page import BasePage


class ProductsPage(BasePage):

    ITEM: str = "[data-test='inventory-item']"
    CONTAINER: str = "#inventory_container"
    SORT_SELECT: str = "[data-test='product-sort-container']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.header = Header(page)

    def _all_cards(self) -> list[ProductCard]:
        return [ProductCard(item) for item in self.page.locator(self.ITEM).all()]

    def get_all_products(self) -> list[Product]:
        return [card.to_product() for card in self._all_cards()]

    def get_products_info(self) -> list[dict]:
        return [
            {"name": p.name, "description": p.description, "price": p.price}
            for p in self.get_all_products()
        ]

    def add_product_to_cart(self, product_name: str) -> None:
        for card in self._all_cards():
            if card.name == product_name:
                card.add_to_cart()
                self.logger.info("Added '%s' to cart", product_name)
                return
        raise ValueError(f"Product '{product_name}' not found")

    def remove_product_from_cart(self, product_name: str) -> None:
        for card in self._all_cards():
            if card.name == product_name:
                card.remove()
                self.logger.info("Removed '%s' from cart", product_name)
                return
        raise ValueError(f"Product '{product_name}' not found")

    def get_product_by_name(self, name: str) -> Optional[ProductCard]:
        for card in self._all_cards():
            if card.name == name:
                return card
        return None

    def expect_loaded(self) -> None:
        self.wait_for_element(self.CONTAINER)
