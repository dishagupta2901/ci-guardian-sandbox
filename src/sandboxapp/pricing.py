"""Toy pricing lookup. NOTE: uses requests.get() directly — a Phase 5
candidate for migration to utils.http.get_with_retry().
"""

from __future__ import annotations

import requests


def get_price_usd(sku: str) -> float:
    response = requests.get(f"https://example-pricing.invalid/v1/price/{sku}")
    response.raise_for_status()
    data = response.json()
    return float(data["price_usd"])
