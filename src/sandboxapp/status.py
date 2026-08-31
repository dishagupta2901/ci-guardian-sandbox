"""Toy upstream-status check. NOTE: uses requests.get() directly — a
Phase 5 candidate for migration to utils.http.get_with_retry().
"""

from __future__ import annotations

import requests


def is_upstream_healthy(service_url: str) -> bool:
    response = requests.get(f"{service_url}/healthz")
    return response.status_code == 200
