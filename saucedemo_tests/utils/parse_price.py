"""Price parsing utility."""

import re


def parse_price(raw: str) -> float:
    cleaned = re.sub(r"[^\d.]", "", raw)
    return float(cleaned) if cleaned else 0.0
