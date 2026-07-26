import logging
from dataclasses import dataclass
from typing import List

from src.models.order import Order
from src.models.product import Product


@dataclass(frozen=True)
class ValidationResult:
    status: str  # "PASSED" or "FAILED"
    expected_total: float
    actual_total: float
    delta: float
    message: str


class OrderValidator:
    def __init__(self) -> None:
        self.logger = logging.getLogger(self.__class__.__name__)

    def validate(self, order: Order) -> ValidationResult:
        products_total = sum(p.price for p in order.products)
        expected = round(products_total + order.tax, 2)
        actual = round(order.total, 2)
        delta = round(abs(expected - actual), 2)
        if delta < 0.01:
            status = "PASSED"
            message = f"Total ${actual:.2f} matches sum of products (${products_total:.2f}) + tax (${order.tax:.2f})"
        else:
            status = "FAILED"
            message = (
                f"Total ${actual:.2f} does NOT match expected ${expected:.2f} "
                f"(products ${products_total:.2f} + tax ${order.tax:.2f}, delta=${delta:.2f})"
            )
        self.logger.info("Validation %s: %s", status, message)
        return ValidationResult(
            status=status,
            expected_total=expected,
            actual_total=actual,
            delta=delta,
            message=message,
        )
