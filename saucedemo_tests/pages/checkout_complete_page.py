"""Checkout complete page object — order confirmation."""

from playwright.sync_api import Page

from saucedemo_tests.pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def header_text(self) -> str:
        ...

    @property
    def complete_text(self) -> str:
        ...

    def back_home(self) -> None:
        ...

    def expect_loaded(self) -> None:
        ...
