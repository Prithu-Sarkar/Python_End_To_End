"""Reading CSV files and writing JSON files."""

import csv
import json
import logging
from pathlib import Path

from .errors import ConverterError

logger = logging.getLogger(__name__)


def read_csv_rows(path):
    """Return (column_names, list_of_row_dicts)."""
    path = Path(path)
    try:
        with path.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            return reader.fieldnames, rows
    except FileNotFoundError as exc:
        raise ConverterError(f"Input file not found: {path}") from exc
    except UnicodeDecodeError as exc:
        raise ConverterError(f"Input file is not valid UTF-8 text: {path}") from exc
    except OSError as exc:
        raise ConverterError(f"Could not read input file: {path}") from exc


def write_json_records(records, path):
    """Write records to a JSON file, creating folders if needed."""
    path = Path(path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=2)
    except OSError as exc:
        logger.exception("Could not write output file path=%s", path)
        raise ConverterError(f"Could not write output file: {path}") from exc
    logger.debug("Wrote JSON file path=%s records=%d", path, len(records))
