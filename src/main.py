"""Entry point — runs the end-to-end checkout scenario."""

import logging

from src.config.settings import settings
from src.core.browser import BrowserFactory
from src.exporters import XlsxExporter
from src.tests.test_checkout import CheckoutScenario


def main() -> None:
    logging.basicConfig(level=settings.LOG_LEVEL, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    with BrowserFactory() as factory:
        page = factory.create_page()
        scenario = CheckoutScenario(page)
        order = scenario.run()
        XlsxExporter().export(order)


if __name__ == "__main__":
    main()
