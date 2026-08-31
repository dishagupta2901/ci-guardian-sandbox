from __future__ import annotations

from unittest.mock import MagicMock, patch

import requests

from sandboxapp.utils.http import get_with_retry


def test_returns_response_on_first_success() -> None:
    ok_response = MagicMock(status_code=200)
    with patch("sandboxapp.utils.http.requests.get", return_value=ok_response) as mock_get:
        result = get_with_retry("https://example.invalid/ok")
    assert result is ok_response
    assert mock_get.call_count == 1


def test_retries_on_5xx_then_succeeds() -> None:
    bad_response = MagicMock(status_code=503)
    ok_response = MagicMock(status_code=200)
    with patch(
        "sandboxapp.utils.http.requests.get",
        side_effect=[bad_response, ok_response],
    ) as mock_get, patch("sandboxapp.utils.http.time.sleep"):
        result = get_with_retry("https://example.invalid/flaky", max_retries=2)
    assert result is ok_response
    assert mock_get.call_count == 2


def test_raises_after_exhausting_retries() -> None:
    with patch(
        "sandboxapp.utils.http.requests.get",
        side_effect=requests.ConnectionError("boom"),
    ), patch("sandboxapp.utils.http.time.sleep"):
        try:
            get_with_retry("https://example.invalid/down", max_retries=2)
        except requests.ConnectionError:
            pass
        else:
            raise AssertionError("expected ConnectionError to propagate")
