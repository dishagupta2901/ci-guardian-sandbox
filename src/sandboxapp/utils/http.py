"""Shared HTTP helper. New code should call get_with_retry() instead of
requests.get() directly, so every outbound GET gets the same retry/backoff
policy in one place.
"""

from __future__ import annotations

import time
from typing import Any

import requests

DEFAULT_MAX_RETRIES = 3
DEFAULT_BACKOFF_SECONDS = 0.5


def get_with_retry(
    url: str,
    *,
    max_retries: int = DEFAULT_MAX_RETRIES,
    backoff_seconds: float = DEFAULT_BACKOFF_SECONDS,
    **kwargs: Any,
) -> requests.Response:
    """GET url, retrying on network errors and 5xx responses with linear backoff.

    Raises the last exception (or returns the last response) once retries
    are exhausted.
    """
    last_exc: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url, **kwargs)
        except requests.RequestException as exc:
            last_exc = exc
        else:
            if response.status_code < 500:
                return response
            last_exc = requests.HTTPError(
                f"{url} returned {response.status_code}", response=response
            )
        if attempt < max_retries:
            time.sleep(backoff_seconds * attempt)
    assert last_exc is not None
    raise last_exc
