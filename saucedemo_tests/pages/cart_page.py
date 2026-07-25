"""Shopping cart page object."""

from playwright.sync_api import Page

from saucedemo_tests.config.settings import settings
from saucedemo_tests.config.urls import Routes
from saucedemo_tests.pages.base_page import BasePage


class CartPage(BasePage):

    CART_LIST: str = "[data-test='cart-list']"
    CART_ITEM: str = "[data-test='inventory-item']"
    ITEM_NAME: str = "[data-test='inventory-item-name']"
    ITEM_PRICE: str = "[data-test='inventory-item-price']"
    REMOVE_BTN: str = "button[data-test^='remove-']"
    CHECKOUT_BTN: str = "[data-test='checkout']"
    CONTINUE_SHOPPING: str = "[data-test='continue-shopping']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open_cart(self) -> None:
        self.open(settings.BASE_URL + Routes.CART)
        self.wait_for_element(self.CART_LIST)

    def get_cart_items(self) -> list[str]:
        return self.get_texts(self.ITEM_NAME)

    def remove_item(self, product_name: str) -> None:
        self.logger.info("Removing '%s' from cart", product_name)
        item = self.page.locator(self.CART_ITEM).filter(has_text=product_name)
        item.locator(self.REMOVE_BTN).click()

    def checkout(self) -> None:
        self.click(self.CHECKOUT_BTN)

    def continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING)

    def expect_loaded(self) -> None:
        self.wait_for_element(self.CART_LIST)
