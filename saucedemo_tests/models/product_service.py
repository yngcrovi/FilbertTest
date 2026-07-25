"""Data layer for product operations."""

from typing import Any


def remove_product(products: list[dict[str, Any]], product_name: str) -> list[dict[str, Any]]:
    return [p for p in products if p["name"] != product_name]
