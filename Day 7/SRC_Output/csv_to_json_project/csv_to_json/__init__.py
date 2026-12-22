"""csv_to_json: validate student score CSV files and convert them to JSON."""

from .converter import convert_file
from .errors import ConverterError, InvalidRecordError

__version__ = "1.0.0"
__all__ = ["convert_file", "ConverterError", "InvalidRecordError"]
