"""Login page object — authentication form."""

from typing import Optional

from playwright.sync_api import Page

from saucedemo_tests.config.settings import settings
from saucedemo_tests.models.user import User
from saucedemo_tests.pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME_INPUT: str = "#user-name"
    PASSWORD_INPUT: str = "#password"
    LOGIN_BUTTON: str = "#login-button"
    ERROR_CONTAINER: str = "[data-test='error']"
    ERROR_DISMISS: str = "[data-test='error-button']"
    LOGIN_LOGO: str = ".login_logo"
    BOT_IMAGE: str = ".bot_column"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open(self) -> None:
        super().open(settings.BASE_URL)
        self.wait_for_element(self.LOGIN_LOGO)

    def login(self, user: User) -> None:
        self.logger.info("Logging in as '%s'", user.username)
        self.type(self.USERNAME_INPUT, user.username)
        self.type(self.PASSWORD_INPUT, user.password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> Optional[str]:
        if self.is_visible(self.ERROR_CONTAINER):
            return self.get_text(self.ERROR_CONTAINER)
        return None

    def dismiss_error(self) -> None:
        if self.is_visible(self.ERROR_DISMISS):
            self.click(self.ERROR_DISMISS)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self.ERROR_CONTAINER)

    def expect_loaded(self) -> None:
        self.wait_for_element(self.LOGIN_LOGO)
        self.expect_url(settings.BASE_URL + "/")
