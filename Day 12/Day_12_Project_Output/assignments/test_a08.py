import logging

logger = logging.getLogger(__name__)


def drop_missing(values):
    result = [v for v in values if v is not None]
    removed = len(values) - len(result)
    if removed:
        logger.warning("Removed %d missing values", removed)
    return result


def test_removes_and_logs(caplog):
    assert drop_missing([1, None, 0]) == [1, 0]
    assert "Removed 1 missing values" in caplog.text


def test_no_warning(caplog):
    assert drop_missing([1, 2]) == [1, 2]
    assert caplog.text == ""
