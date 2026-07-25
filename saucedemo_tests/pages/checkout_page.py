"""Checkout page object — handles all checkout steps."""

from typing import Optional

from playwright.sync_api import Download, Page

from saucedemo_tests.pages.base_page import BasePage
from saucedemo_tests.utils.parse_price import parse_price


class CheckoutPage(BasePage):

    STEP_ONE_FORM: str = "[data-test='checkout-info-container']"
    FIRST_NAME: str = "[data-test='firstName']"
    LAST_NAME: str = "[data-test='lastName']"
    POSTAL_CODE: str = "[data-test='postalCode']"
    CONTINUE_BTN: str = "[data-test='continue']"
    CANCEL_BTN: str = "[data-test='cancel']"
    ERROR: str = "[data-test='error']"

    STEP_TWO_SUMMARY: str = "[data-test='checkout-summary-container']"
    SUMMARY_VALUE: str = ".summary_value"
    TAX_LABEL: str = "[data-test='tax-label']"
    TOTAL_LABEL: str = "[data-test='total-label']"
    FINISH_BTN: str = "[data-test='finish']"

    COMPLETE_CONTAINER: str = "#checkout_complete_container"
    COMPLETE_HEADER: str = "[data-test='complete-header']"
    COMPLETE_TEXT: str = "[data-test='complete-text']"
    BACK_HOME_BTN: str = "[data-test='back-to-products']"

    CHECKOUT_BTN: str = "[data-test='checkout']"
    DOWNLOAD_BTN: str = "[data-test='download-receipt']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def start_checkout(self) -> None:
        self.logger.info("Starting checkout from cart")
        self.click(self.CHECKOUT_BTN)
        self.wait_for_element(self.STEP_ONE_FORM)

    def fill_form(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.logger.info("Filling checkout form: %s %s, %s", first_name, last_name, postal_code)
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def continue_checkout(self) -> None:
        self.logger.info("Continuing to checkout overview")
        self.click(self.CONTINUE_BTN)
        self.wait_for_element(self.STEP_TWO_SUMMARY)

    def finish_checkout(self) -> None:
        self.logger.info("Finishing checkout")
        self.click(self.FINISH_BTN)
        self.wait_for_element(self.COMPLETE_CONTAINER)

    def get_order_summary(self) -> dict:
        self.wait_for_element(self.STEP_TWO_SUMMARY)
        payment_info = self.page.locator(self.SUMMARY_VALUE).nth(0).text_content() or ""
        shipping_info = self.page.locator(self.SUMMARY_VALUE).nth(1).text_content() or ""
        summary = {
            "payment_info": payment_info.strip(),
            "shipping_info": shipping_info.strip(),
            "tax": parse_price(self.get_text(self.TAX_LABEL)),
            "total": parse_price(self.get_text(self.TOTAL_LABEL)),
        }
        self.logger.info("Order summary: %s", summary)
        return summary

    def download_receipt(self, save_path: str = "order.pdf") -> Download:
        self.logger.info("Downloading receipt to %s", save_path)
        with self.page.expect_download() as download_info:
            self.click(self.DOWNLOAD_BTN)
        download = download_info.value
        download.save_as(save_path)
        self.logger.info("Receipt saved: %s (size: %d bytes)", save_path, download.suggested_filename)
        return download

    def cancel(self) -> None:
        self.logger.info("Cancelling checkout")
        self.click(self.CANCEL_BTN)

    def get_error(self) -> Optional[str]:
        if self.is_visible(self.ERROR):
            return self.get_text(self.ERROR)
        return None

    def get_complete_header(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    def back_home(self) -> None:
        self.logger.info("Returning to products from complete page")
        self.click(self.BACK_HOME_BTN)

    def expect_step_one_loaded(self) -> None:
        self.wait_for_element(self.STEP_ONE_FORM)

    def expect_step_two_loaded(self) -> None:
        self.wait_for_element(self.STEP_TWO_SUMMARY)

    def expect_complete_loaded(self) -> None:
        self.wait_for_element(self.COMPLETE_CONTAINER)
