"""Browser factory with dependency injection support."""

import logging
from typing import Optional

from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from src.config.settings import settings


class BrowserFactory:
    """Creates and manages Playwright browser instances."""

    def __init__(self, headless: Optional[bool] = None) -> None:
        self._playwright: Optional[Playwright] = None
        self._browser: Optional[Browser] = None
        self._headless = headless if headless is not None else settings.HEADLESS
        self.logger = logging.getLogger(self.__class__.__name__)

    def __enter__(self) -> "BrowserFactory":
        cm = sync_playwright()
        self._playwright = cm.__enter__()
        self._cm = cm
        self._browser = self._launch()
        return self

    def __exit__(self, *args: object) -> None:
        if self._browser:
            self._browser.close()
        if self._playwright:
            self._cm.__exit__(*args)

    def _launch(self) -> Browser:
        self.logger.info("Launching %s (headless=%s)", settings.BROWSER, self._headless)
        launcher = getattr(self._playwright, settings.BROWSER)
        return launcher.launch(
            headless=self._headless,
            slow_mo=settings.SLOW_MO,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
            ],
        )

    @property
    def browser(self) -> Browser:
        if not self._browser:
            raise RuntimeError("Browser not initialized. Use context manager.")
        return self._browser

    def create_page(self) -> Page:
        context: BrowserContext = self.browser.new_context(
            viewport={"width": settings.VIEWPORT_WIDTH, "height": settings.VIEWPORT_HEIGHT},
        )
        return context.new_page()
