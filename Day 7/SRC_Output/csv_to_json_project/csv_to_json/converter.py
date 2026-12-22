"""The main conversion logic."""

import logging

from .errors import ConverterError, InvalidRecordError
from .io_utils import read_csv_rows, write_json_records
from .validation import check_header, validate_row

logger = logging.getLogger(__name__)


def convert_file(input_path, output_path, strict=False):
    """Convert a CSV file to JSON. Returns a small summary dictionary."""
    logger.info("Conversion started input=%s output=%s strict=%s", input_path, output_path, strict)

    fieldnames, rows = read_csv_rows(input_path)
    check_header(fieldnames)

    valid_records = []
    skipped = 0
    for row_number, row in enumerate(rows, start=2):      # line 1 is the header
        try:
            valid_records.append(validate_row(row, row_number))
        except InvalidRecordError as exc:
            if strict:
                raise                                       # stop at the first bad row
            skipped += 1
            logger.warning("Skipping malformed row row=%d reason=%s", exc.row_number, exc.message)

    if not valid_records:
        raise ConverterError("No valid records found; nothing was written")

    write_json_records(valid_records, output_path)

    summary = {"total_rows": len(rows), "valid": len(valid_records), "skipped": skipped}
    logger.info("Conversion finished total=%d valid=%d skipped=%d",
                summary["total_rows"], summary["valid"], summary["skipped"])
    return summary
