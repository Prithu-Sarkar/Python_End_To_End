from unittest.mock import Mock


def summarize(client, text: str) -> str:
    try:
        return client.complete(f"Summarize: {text}")
    except ConnectionError:
        return "unavailable"


def test_success():
    client = Mock()
    client.complete.return_value = "short text"
    assert summarize(client, "long text") == "short text"
    client.complete.assert_called_once_with("Summarize: long text")


def test_connection_error():
    client = Mock()
    client.complete.side_effect = ConnectionError
    assert summarize(client, "x") == "unavailable"
