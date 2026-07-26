"""Product entity and sort options."""

from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class Product:
    name: str
    description: str
    price: float


class SortOption(Enum):
    NAME_A_TO_Z = "az"
    NAME_Z_TO_A = "za"
    PRICE_LOW_TO_HIGH = "lohi"
    PRICE_HIGH_TO_LOW = "hilo"
