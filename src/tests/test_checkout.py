"""End-to-end checkout scenario as a testable class."""

import logging
from pathlib import Path
from typing import List

from playwright.sync_api import Page

from src.config.settings import settings
from src.exporters.pdf_exporter import PdfExporter
from src.models.order import Order
from src.models.product import Product
from src.models.product_service import remove_product
from src.models.user import Users
from src.pages import CartPage, CheckoutPage, LoginPage, ProductsPage
from src.services.order_validator import OrderValidator


OUTPUT_DIR = Path(__file__).resolve().parent.parent.parent / "output"


class CheckoutScenario:
    ADDED_PRODUCT_NAMES = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
    REMOVED_PRODUCT_NAME = "Sauce Labs Bike Light"

    def __init__(self, page: Page) -> None:
        self._page = page
        self._logger = logging.getLogger(self.__class__.__name__)
        self._validator = OrderValidator()
        self._validation_result = None

    def run(self) -> Order:
        products = self._add_products()
        products = self._remove_in_memory(products)
        self._open_cart()
        self._remove_from_cart(products)
        order = self._checkout(products)
        self._generate_pdf(order)
        self._logger.info("Scenario completed successfully")
        return order

    def _add_products(self) -> List[Product]:
        products_page = self._login()
        added: List[Product] = []
        for name in self.ADDED_PRODUCT_NAMES:
            products_page.add_product_to_cart(name)
            card = products_page.get_product_by_name(name)
            added.append(Product(name=card.name, description=card.description, price=card.price))
        self._logger.info("Added %d products: %s", len(added), [p.name for p in added])
        return added

    def _login(self) -> ProductsPage:
        login_page = LoginPage(self._page)
        login_page.open()
        login_page.login(Users.STANDARD)
        products_page = ProductsPage(self._page)
        products_page.expect_loaded()
        self._logger.info("Logged in as %s", Users.STANDARD.username)
        return products_page

    def _remove_in_memory(self, products: List[Product]) -> List[Product]:
        result = remove_product(products, self.REMOVED_PRODUCT_NAME)
        self._logger.info("Removed '%s' from memory: %d -> %d", self.REMOVED_PRODUCT_NAME, len(products), len(result))
        return result

    def _open_cart(self) -> CartPage:
        cart_page = CartPage(self._page)
        cart_page.open_cart()
        items = cart_page.get_cart_items()
        self._logger.info("Cart contains %d items: %s", len(items), items)
        return cart_page

    def _remove_from_cart(self, products: List[Product]) -> None:
        cart_page = CartPage(self._page)
        cart_page.remove_item(self.REMOVED_PRODUCT_NAME)
        remaining = cart_page.get_cart_items()
        expected_names = [p.name for p in products]
        assert remaining == expected_names, f"Cart mismatch: {remaining} != {expected_names}"
        self._logger.info("Removed '%s' from cart", self.REMOVED_PRODUCT_NAME)

    def _checkout(self, products: List[Product]) -> Order:
        checkout = CheckoutPage(self._page)
        checkout.start_checkout()
        checkout.fill_form("John", "Doe", "12345")
        checkout.continue_checkout()
        order = checkout.get_order_summary(products)
        checkout.finish_checkout()

        self._validation_result = self._validator.validate(order)
        self._logger.info("Order validation: %s", self._validation_result.status)
        return order

    def _generate_pdf(self, order: Order) -> None:
        pdf_path = str(OUTPUT_DIR / "order.pdf")
        PdfExporter(pdf_path).export(order, self._validation_result)
