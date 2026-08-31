from __future__ import annotations

from unittest.mock import MagicMock, patch

from sandboxapp.weather import get_current_temperature


def test_get_current_temperature_parses_response() -> None:
    response = MagicMock()
    response.json.return_value = {"temperature_c": 21.5}
    with patch("sandboxapp.weather.requests.get", return_value=response):
        assert get_current_temperature("Pune") == 21.5
