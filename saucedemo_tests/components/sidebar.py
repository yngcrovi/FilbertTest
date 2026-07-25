"""Sidebar component — logout, reset app state, navigation links."""

from saucedemo_tests.pages.base_page import BasePage


class Sidebar(BasePage):

    LOGOUT_BTN: str = "#logout_sidebar_link"
    RESET_BTN: str = "#reset_sidebar_link"
    CLOSE_BTN: str = "#react-burger-cross-btn"
    BURGER_BTN: str = "#react-burger-menu-btn"

    def _open(self) -> None:
        if not self.is_visible(self.LOGOUT_BTN):
            self.click(self.BURGER_BTN)

    def logout(self) -> None:
        self._open()
        self.click(self.LOGOUT_BTN)

    def reset_app_state(self) -> None:
        self._open()
        self.click(self.RESET_BTN)
        self.click(self.CLOSE_BTN)
