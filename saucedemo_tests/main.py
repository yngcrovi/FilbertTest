"""End-to-end checkout scenario."""

import logging
from typing import Any

from playwright.sync_api import Browser, Page, Playwright, sync_playwright

from saucedemo_tests.config.settings import settings
from saucedemo_tests.models.product_service import remove_product
from saucedemo_tests.models.user import Users
from saucedemo_tests.pages import CartPage, CheckoutPage, LoginPage, ProductsPage
from saucedemo_tests.utils.logger import setup_logger
from saucedemo_tests.utils.xlsx_reporter import save_order_report

logger = setup_logger("scenario")


def _launch_browser(p: Playwright) -> Browser:
    logger.info("Launching %s (headless=%s)", settings.BROWSER, settings.HEADLESS)
    launcher = getattr(p, settings.BROWSER)
    return launcher.launch(headless=settings.HEADLESS, slow_mo=settings.SLOW_MO)


def step_login(page: Page) -> ProductsPage:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(Users.STANDARD)
    products_page = ProductsPage(page)
    products_page.expect_loaded()
    logger.info("Login successful")
    return products_page


def step_add_products(products_page: ProductsPage) -> list[dict[str, Any]]:
    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bike Light")
    products_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    all_products = products_page.get_products_info()
    assert len(all_products) == 6, f"Expected 6 products, got {len(all_products)}"
    logger.info("3 products added to cart")
    return all_products


def step_remove_in_memory(all_products: list[dict[str, Any]]) -> list[dict[str, Any]]:
    filtered = remove_product(all_products, "Sauce Labs Bike Light")
    assert len(filtered) == len(all_products) - 1
    logger.info("Removed Bike Light from memory (%d -> %d)", len(all_products), len(filtered))
    return filtered


def step_open_cart(page: Page) -> CartPage:
    cart_page = CartPage(page)
    cart_page.open_cart()
    items = cart_page.get_cart_items()
    assert len(items) == 2, f"Expected 2 cart items, got {len(items)}"
    logger.info("Cart items: %s", items)
    return cart_page


def step_remove_from_cart(cart_page: CartPage) -> None:
    cart_page.remove_item("Sauce Labs Bolt T-Shirt")
    remaining = cart_page.get_cart_items()
    assert len(remaining) == 1
    logger.info("Removed T-Shirt from cart. Remaining: %s", remaining)


def step_checkout(page: Page) -> CheckoutPage:
    checkout = CheckoutPage(page)
    checkout.start_checkout()
    checkout.fill_form("John", "Doe", "12345")
    checkout.continue_checkout()
    return checkout


def step_get_order_summary(checkout: CheckoutPage) -> dict[str, Any]:
    summary = checkout.get_order_summary()
    assert summary["total"] > 0, f"Invalid total: {summary['total']}"
    assert summary["tax"] > 0, f"Invalid tax: {summary['tax']}"
    assert summary["payment_info"], "Payment info is empty"
    logger.info("Order summary valid: %s", summary)
    return summary


def step_download_receipt(checkout: CheckoutPage) -> None:
    checkout.download_receipt("order.pdf")
    logger.info("Receipt downloaded")


def step_save_xlsx(products: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    save_order_report(
        products=products,
        payment_info=summary["payment_info"],
        shipping_info=summary["shipping_info"],
        tax=summary["tax"],
        total=summary["total"],
        file_path="result.xlsx",
    )
    logger.info("XLSX report saved")


def run_scenario() -> None:
    with sync_playwright() as pw:
        browser = _launch_browser(pw)
        page = browser.new_page()

        try:
            products_page = step_login(page)
            all_products = step_add_products(products_page)
            filtered_products = step_remove_in_memory(all_products)
            cart_page = step_open_cart(page)
            step_remove_from_cart(cart_page)
            checkout = step_checkout(page)
            summary = step_get_order_summary(checkout)
            checkout.finish_checkout()
            step_download_receipt(checkout)
            step_save_xlsx(filtered_products, summary)

            logger.info("Scenario completed successfully")
        finally:
            browser.close()


def main() -> None:
    logging.basicConfig(level=settings.LOG_LEVEL, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    run_scenario()


if __name__ == "__main__":
    main()
