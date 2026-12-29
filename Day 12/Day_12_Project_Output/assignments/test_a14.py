from unittest.mock import patch

import pytest
import requests


def open_tickets() -> int:
    response = requests.get("https://api.example.com/tickets", timeout=5)
    response.raise_for_status()
    return response.json()["open"]


@patch("requests.get")
def test_success(mock_get):
    mock_get.return_value.json.return_value = {"open": 3}
    assert open_tickets() == 3


@patch("requests.get")
def test_http_error(mock_get):
    mock_get.return_value.raise_for_status.side_effect = requests.HTTPError
    with pytest.raises(requests.HTTPError):
        open_tickets()
