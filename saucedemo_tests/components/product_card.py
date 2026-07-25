"""ProductCard component — encapsulates one product card locator."""

from playwright.sync_api import Locator

from saucedemo_tests.models.product import Product
from saucedemo_tests.utils.parse_price import parse_price


class ProductCard:

    def __init__(self, root: Locator) -> None:
        self._root = root

    @property
    def name(self) -> str:
        return (self._root.locator("[data-test='inventory-item-name']").text_content() or "").strip()

    @property
    def description(self) -> str:
        return (self._root.locator("[data-test='inventory-item-desc']").text_content() or "").strip()

    @property
    def price(self) -> float:
        raw = self._root.locator("[data-test='inventory-item-price']").text_content() or "0"
        return parse_price(raw)

    def to_product(self) -> Product:
        return Product(name=self.name, description=self.description, price=self.price)

    def add_to_cart(self) -> None:
        self._root.locator("button[data-test^='add-to-cart']").click()

    def remove(self) -> None:
        self._root.locator("button[data-test^='remove']").click()

    def is_added_to_cart(self) -> bool:
        return self._root.locator("button[data-test^='remove']").is_visible()
