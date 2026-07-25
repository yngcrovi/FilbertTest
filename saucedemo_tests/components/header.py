"""Header component — cart badge, app logo, burger menu."""

from playwright.sync_api import Page

from saucedemo_tests.pages.base_page import BasePage


class Header(BasePage):

    TITLE: str = ".title"
    CART_BADGE: str = ".shopping_cart_badge"
    CART_LINK: str = ".shopping_cart_link"
    BURGER_BTN: str = "#react-burger-menu-btn"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def title(self) -> str:
        return self.get_text(self.TITLE)

    @property
    def cart_badge_count(self) -> int:
        if self.is_visible(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def open_cart(self) -> None:
        self.click(self.CART_LINK)

    def open_sidebar(self) -> None:
        self.click(self.BURGER_BTN)
