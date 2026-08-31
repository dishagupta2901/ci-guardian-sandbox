"""Toy weather lookup. NOTE: uses requests.get() directly — a Phase 5
candidate for migration to utils.http.get_with_retry().
"""

from __future__ import annotations

import requests


def get_current_temperature(city: str) -> float:
    response = requests.get(f"https://example-weather.invalid/v1/current?city={city}")
    response.raise_for_status()
    data = response.json()
    return float(data["temperature_c"])
