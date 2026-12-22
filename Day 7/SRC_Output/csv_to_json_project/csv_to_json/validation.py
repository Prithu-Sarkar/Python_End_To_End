"""Rules that decide whether a record is valid."""

from .errors import ConverterError, InvalidRecordError

REQUIRED_FIELDS = ["id", "name", "score"]


def check_header(fieldnames):
    """Make sure the CSV has all required columns."""
    if not fieldnames:
        raise ConverterError("CSV file is empty or has no header row")
    missing = [field for field in REQUIRED_FIELDS if field not in fieldnames]
    if missing:
        raise ConverterError(f"CSV is missing required columns: {missing}")


def validate_row(row, row_number):
    """Return a cleaned record, or raise InvalidRecordError."""
    for field in REQUIRED_FIELDS:
        value = row.get(field)
        if value is None or str(value).strip() == "":
            raise InvalidRecordError(row_number, f"missing value for '{field}'")

    try:
        record_id = int(row["id"])
        score = int(row["score"])
    except ValueError as exc:
        raise InvalidRecordError(row_number, "id and score must be whole numbers") from exc

    if not 0 <= score <= 100:
        raise InvalidRecordError(row_number, f"score {score} is outside 0-100")

    return {"id": record_id, "name": str(row["name"]).strip(), "score": score}
