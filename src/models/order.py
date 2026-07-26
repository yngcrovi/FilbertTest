from dataclasses import dataclass, field

from src.models.product import Product


@dataclass(frozen=True)
class Order:
    products: list[Product]
    payment_info: str
    shipping_info: str
    tax: float
    total: float
