"""Data layer for product operations."""

from typing import List

from src.models.product import Product


def remove_product(products: List[Product], product_name: str) -> List[Product]:
    return [p for p in products if p.name != product_name]


def remove_product_dict(products: list[dict], product_name: str) -> list[dict]:
    return [p for p in products if p["name"] != product_name]
