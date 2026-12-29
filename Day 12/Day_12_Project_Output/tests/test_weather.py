from unittest.mock import Mock, patch

import pytest
import requests

from src.weather import get_temperature


@patch("src.weather.requests.get")
def test_get_temperature(mock_get):
    mock_get.return_value = Mock(**{"json.return_value": {"temperature": 31.5}})

    assert get_temperature("Delhi") == 31.5
    mock_get.assert_called_once_with(
        "https://api.example.com/weather", params={"city": "Delhi"}, timeout=5
    )


@patch("src.weather.requests.get", side_effect=requests.Timeout)
def test_timeout(mock_get):
    with pytest.raises(requests.Timeout):
        get_temperature("Delhi")
