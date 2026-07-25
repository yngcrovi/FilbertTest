"""Checkout step one page object — shipping information form."""

from dataclasses import dataclass
from typing import Optional

from playwright.sync_api import Page

from saucedemo_tests.pages.base_page import BasePage


@dataclass
class CheckoutInfo:
    first_name: str
    last_name: str
    postal_code: str


class CheckoutStepOnePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def fill_shipping_info(self, info: CheckoutInfo) -> None:
        ...

    def continue_checkout(self) -> None:
        ...

    def cancel(self) -> None:
        ...

    def get_error(self) -> Optional[str]:
        ...

    def expect_loaded(self) -> None:
        ...
