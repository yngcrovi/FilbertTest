"""Checkout step two (overview) page object — order summary."""

from playwright.sync_api import Page

from saucedemo_tests.pages.base_page import BasePage


class CheckoutStepTwoPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def item_names(self) -> list[str]:
        ...

    @property
    def item_prices(self) -> list[float]:
        ...

    @property
    def item_total(self) -> float:
        ...

    @property
    def tax(self) -> float:
        ...

    @property
    def total(self) -> float:
        ...

    def finish(self) -> None:
        ...

    def cancel(self) -> None:
        ...

    def expect_loaded(self) -> None:
        ...
