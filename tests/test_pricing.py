from __future__ import annotations

from unittest.mock import MagicMock, patch

from sandboxapp.pricing import get_price_usd


def test_get_price_usd_parses_response() -> None:
    response = MagicMock()
    response.json.return_value = {"price_usd": 9.99}
    with patch("sandboxapp.pricing.requests.get", return_value=response):
        assert get_price_usd("sku-123") == 9.99
