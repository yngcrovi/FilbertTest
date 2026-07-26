"""Base page object wrapping Playwright Page with common actions and logging."""

import logging
from typing import Optional

from playwright.sync_api import Locator, Page, TimeoutError as PlaywrightTimeoutError, expect

from src.config.settings import settings


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)

    def open(self, url: str, timeout: Optional[float] = None) -> None:
        self.logger.info("Navigating to %s", url)
        remaining = (timeout or settings.DEFAULT_TIMEOUT) / 1000.0
        for attempt in range(settings.RETRY_TIMES + 1):
            try:
                self.page.goto(url, wait_until="domcontentloaded", timeout=int(remaining * 1000))
                return
            except PlaywrightTimeoutError:
                if attempt < settings.RETRY_TIMES:
                    self.logger.warning("Retry %d/%d for %s", attempt + 1, settings.RETRY_TIMES, url)
                    remaining = max(remaining - 15, 30)
                else:
                    self.logger.error("Timeout while navigating to %s", url)
                    raise

    def find(self, selector: str, timeout: Optional[float] = None) -> Locator:
        self.logger.debug("Finding element: %s", selector)
        locator = self.page.locator(selector)
        if timeout is not None:
            locator = locator.first.wait_for(timeout=timeout)
        return locator

    def click(self, selector: str, timeout: Optional[float] = None) -> None:
        self.logger.info("Clicking element: %s", selector)
        try:
            self.page.locator(selector).click(timeout=timeout or settings.DEFAULT_TIMEOUT)
        except PlaywrightTimeoutError:
            self.logger.error("Timeout while clicking %s", selector)
            raise

    def type(self, selector: str, text: str, timeout: Optional[float] = None) -> None:
        self.logger.info("Typing '%s' into %s", text, selector)
        try:
            self.page.locator(selector).fill(text, timeout=timeout or settings.DEFAULT_TIMEOUT)
        except PlaywrightTimeoutError:
            self.logger.error("Timeout while typing into %s", selector)
            raise

    def wait_for_element(self, selector: str, timeout: Optional[float] = None) -> Locator:
        self.logger.debug("Waiting for element: %s", selector)
        try:
            return self.page.locator(selector).first.wait_for(
                state="visible", timeout=timeout or settings.DEFAULT_TIMEOUT
            )
        except PlaywrightTimeoutError:
            self.logger.error("Timeout waiting for %s", selector)
            raise

    def get_text(self, selector: str, timeout: Optional[float] = None) -> str:
        self.logger.debug("Getting text from: %s", selector)
        try:
            text = self.page.locator(selector).text_content(timeout=timeout or settings.DEFAULT_TIMEOUT) or ""
            return text.strip()
        except PlaywrightTimeoutError:
            self.logger.error("Timeout getting text from %s", selector)
            raise

    def get_texts(self, selector: str) -> list[str]:
        self.logger.debug("Getting all texts from: %s", selector)
        return [t.strip() for t in self.page.locator(selector).all_text_contents()]

    def is_visible(self, selector: str, timeout: Optional[float] = None) -> bool:
        self.logger.debug("Checking visibility: %s", selector)
        return self.page.locator(selector).is_visible(timeout=timeout or settings.DEFAULT_TIMEOUT)

    def is_clickable(self, selector: str) -> bool:
        self.logger.debug("Checking if clickable: %s", selector)
        return self.page.locator(selector).is_enabled()

    def get_attribute(self, selector: str, attr: str) -> Optional[str]:
        self.logger.debug("Getting attribute '%s' from: %s", attr, selector)
        return self.page.locator(selector).get_attribute(attr)

    def select_option(self, selector: str, value: str) -> None:
        self.logger.info("Selecting option '%s' from: %s", value, selector)
        self.page.locator(selector).select_option(value)

    def get_url(self) -> str:
        return self.page.url

    def take_screenshot(self, name: str = "screenshot") -> None:
        path = f"screenshots/{name}.png"
        self.page.screenshot(path=path)
        self.logger.info("Screenshot saved: %s", path)

    def expect_url(self, partial_url: str) -> None:
        self.logger.debug("Expecting URL to contain: %s", partial_url)
        expect(self.page).to_have_url(partial_url)

    def expect_visible(self, selector: str) -> None:
        self.logger.debug("Expecting element visible: %s", selector)
        expect(self.page.locator(selector)).to_be_visible()

    def expect_hidden(self, selector: str) -> None:
        self.logger.debug("Expecting element hidden: %s", selector)
        expect(self.page.locator(selector)).to_be_hidden()

    def expect_count(self, selector: str, count: int) -> None:
        self.logger.debug("Expecting count %d for: %s", count, selector)
        expect(self.page.locator(selector)).to_have_count(count)

    def expect_text(self, selector: str, text: str) -> None:
        self.logger.debug("Expecting text '%s' in: %s", text, selector)
        expect(self.page.locator(selector)).to_have_text(text)
