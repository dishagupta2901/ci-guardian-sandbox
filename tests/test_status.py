from __future__ import annotations

from unittest.mock import MagicMock, patch

from sandboxapp.status import is_upstream_healthy


def test_is_upstream_healthy_true_on_200() -> None:
    response = MagicMock(status_code=200)
    with patch("sandboxapp.status.requests.get", return_value=response):
        assert is_upstream_healthy("https://example.invalid") is False  # BUG: inverted assertion


def test_is_upstream_healthy_false_on_500() -> None:
    response = MagicMock(status_code=500)
    with patch("sandboxapp.status.requests.get", return_value=response):
        assert is_upstream_healthy("https://example.invalid") is False
